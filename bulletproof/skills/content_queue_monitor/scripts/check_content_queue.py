"""
Check Metricool content queue depth and create ClickUp task when running low.
Used by the daily metricool-content-check cron.

Flow:
1. Pull scheduled posts from Metricool API
2. If content ≤ 7 days remaining → create a ClickUp task on the founder's To-Do list
3. DM the founder a summary of what was created
"""
import asyncio
import json
from datetime import datetime, timedelta
from sdk.tools.pd_metricool import pd_metricool_proxy_get
from sdk.tools.pd_clickup import pd_clickup_create_task
from sdk.tools.slack_admin_tools import coworker_send_slack_message

# Metricool config
BLOG_ID = 2421068
USER_ID = 1977731
TIMEZONE_ENCODED = "America%2FNew_York"

# ClickUp config
CLICKUP_WORKSPACE = "2629552"
CLICKUP_SPACE = "90060210667"  # CEO space
CLICKUP_TODO_LIST = "901105874405"  # To-Do list
JOHN_ASSIGNEE_ID = 4789052

# Slack config
JOHN_DM_CHANNEL = "[your-dm-channel]"

# Thresholds
ALERT_THRESHOLD_DAYS = 7


async def get_scheduled_posts():
    """Fetch all scheduled/pending posts from Metricool."""
    today = datetime.now()
    future = today + timedelta(days=90)

    url = (
        f"https://app.metricool.com/api/v2/scheduler/posts"
        f"?blogId={BLOG_ID}&userId={USER_ID}&integrationSource=MCP"
        f"&start={today.strftime('%Y-%m-%d')}T00%3A00%3A00"
        f"&end={future.strftime('%Y-%m-%d')}T23%3A59%3A59"
        f"&timezone={TIMEZONE_ENCODED}&extendedRange=true"
    )

    result = await pd_metricool_proxy_get(url)
    content = result.get('content', '')
    if isinstance(content, str):
        parsed = json.loads(content)
        body = parsed.get('body', {})
        return body.get('data', [])
    return []


def analyze_queue(posts):
    """Analyze the content queue and return stats."""
    today = datetime.now()
    pending = []

    for post in posts:
        providers = post.get('providers', [])
        has_pending = any(p.get('status') == 'PENDING' for p in providers)
        if not has_pending:
            continue

        pub_date_str = post.get('publicationDate', {}).get('dateTime', '')
        if not pub_date_str:
            continue

        pub_date = datetime.strptime(pub_date_str, "%Y-%m-%dT%H:%M:%S")
        if pub_date < today:
            continue

        text = post.get('text', '')[:60]
        networks = [p.get('network') for p in providers]
        pending.append({
            'date': pub_date,
            'date_str': pub_date_str,
            'text': text,
            'networks': networks,
        })

    if not pending:
        return {
            'pending_count': 0,
            'unique_days': 0,
            'days_remaining': 0,
            'last_date': None,
            'posts': [],
        }

    pending.sort(key=lambda x: x['date'])
    unique_dates = set(p['date'].strftime('%Y-%m-%d') for p in pending)
    last_date = pending[-1]['date']
    days_remaining = (last_date - today).days

    return {
        'pending_count': len(pending),
        'unique_days': len(unique_dates),
        'days_remaining': days_remaining,
        'last_date': last_date,
        'last_date_str': last_date.strftime('%B %d'),
        'posts': pending,
    }


async def create_clickup_task(stats):
    """Create a ClickUp task for the founder to clip more content."""
    days = stats['days_remaining']
    last = stats['last_date_str']
    unique = stats['unique_days']

    # Set priority based on urgency
    if days <= 3:
        priority = "Urgent"
        urgency_label = "CRITICAL"
    elif days <= 5:
        priority = "High"
        urgency_label = "getting low"
    else:
        priority = "Normal"
        urgency_label = "running low"

    # Due date: give the founder 2-3 days to clip before content runs out
    due_date = stats['last_date'] - timedelta(days=2)
    due_date_str = due_date.strftime('%Y-%m-%dT09:00:00Z')

    task_name = f"🎬 Clip more short-form content — Metricool queue {urgency_label}"

    description = (
        f"Your Metricool content schedule is {urgency_label}.\n\n"
        f"**Current status:**\n"
        f"• {unique} days of content remaining\n"
        f"• Last scheduled post: {last}\n"
        f"• Content runs out in ~{days} days\n\n"
        f"**What to do:**\n"
        f"Record and clip more short-form reels/shorts so your VA can schedule "
        f"them in Metricool. Aim for at least 2-3 weeks of daily content.\n\n"
        f"---\n"
        f"*Task auto-created by Viktor based on Metricool queue monitoring.*"
    )

    result = await pd_clickup_create_task(
        workspaceId=CLICKUP_WORKSPACE,
        spaceId=CLICKUP_SPACE,
        listId=CLICKUP_TODO_LIST,
        name=task_name,
        description=description,
        priority=priority,
        assignees=[JOHN_ASSIGNEE_ID],
        dueDate=due_date_str,
        dueDateTime=True,
        status="on deck",
    )

    # Extract task URL from result
    content = result.get('content', '')
    task_url = None
    task_id = None
    if isinstance(content, str):
        try:
            parsed = json.loads(content)
            task_url = parsed.get('url', '')
            task_id = parsed.get('id', '')
        except:
            pass

    return {
        'name': task_name,
        'priority': priority,
        'due_date': due_date.strftime('%B %d'),
        'url': task_url,
        'task_id': task_id,
    }


async def send_summary_dm(task_info, stats):
    """DM the founder a summary of the task created."""
    days = stats['days_remaining']

    task_link = f"<{task_info['url']}|View task>" if task_info.get('url') else ""

    blocks = [
        {
            "type": "section",
            "text": {
                "type": "mrkdwn",
                "text": "📋 *Viktor created a ClickUp task for you:*"
            }
        },
        {
            "type": "section",
            "text": {
                "type": "mrkdwn",
                "text": (
                    f"*{task_info['name']}*\n"
                    f"• Priority: *{task_info['priority']}*\n"
                    f"• Due: *{task_info['due_date']}*\n"
                    f"• Reason: Metricool queue has ~{days} days of content left\n"
                    f"{task_link}"
                )
            }
        },
        {
            "type": "context",
            "elements": [
                {
                    "type": "mrkdwn",
                    "text": "Reply here if this task shouldn't have been created and I'll remove it."
                }
            ]
        }
    ]

    await coworker_send_slack_message(
        channel_id=JOHN_DM_CHANNEL,
        blocks=blocks,
        reflection="Informing the founder about a ClickUp task Viktor created for his content queue. Factual and actionable.",
        do_send=True,
    )


async def main():
    posts = await get_scheduled_posts()
    stats = analyze_queue(posts)

    print(f"Pending posts: {stats['pending_count']}")
    print(f"Unique scheduled days: {stats['unique_days']}")
    print(f"Days remaining: {stats['days_remaining']}")

    if stats['days_remaining'] <= ALERT_THRESHOLD_DAYS:
        print(f"ALERT: Content queue at {stats['days_remaining']} days — creating ClickUp task")
        task_info = await create_clickup_task(stats)
        print(f"Task created: {task_info['name']}")
        await send_summary_dm(task_info, stats)
        print("Summary DM sent to the founder")
    else:
        print(f"OK: {stats['days_remaining']} days of content remaining — no action needed")


if __name__ == "__main__":
    asyncio.run(main())
