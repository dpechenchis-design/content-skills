---
name: content_queue_monitor
description: Use when the Metricool queue depth cron fires or the founder asks about content scheduling status. DO NOT trigger for content creation, posting strategy, or non-scheduling Metricool questions.
---

## Overview

Monitors the Metricool content queue for the bulletproof.the founder brand and creates a ClickUp task when scheduled content is running low (≤7 days remaining). your VA schedules daily reels and shorts in Metricool.

## Key Details

- **Brand**: bulletproof.the founder (blogId: 2421068, userId: 1977731)
- **Timezone**: America/New_York
- **Alert threshold**: 7 days of scheduled content remaining
- **Cron**: Daily at 9am ET (`/metricool/content-check`)
- **Slack DM channel**: [your-dm-channel]

## Alert Flow

1. Check Metricool API for pending scheduled posts
2. If ≤7 days remaining → create ClickUp task on the founder's To-Do list
3. DM the founder a summary of the task for confirmation

## ClickUp Config

- **Workspace**: [Your Company Name] (2629552)
- **Space**: CEO (90060210667)
- **To-Do List**: 901105874405
- **the founder's assignee ID**: 4789052
- **Statuses**: idea → on deck → in progress → complete
- **Priority mapping**: ≤7d = Normal, ≤5d = High, ≤3d = Urgent

## Metricool API

Base URL: `https://app.metricool.com/api`

### Get Brands
```
GET /v2/settings/brands?userId={userId}&integrationSource=MCP
```

### Get Scheduled Posts
```
GET /v2/scheduler/posts?blogId={blogId}&userId={userId}&integrationSource=MCP&start={date}T00%3A00%3A00&end={date}T23%3A59%3A59&timezone=America%2FNew_York&extendedRange=true
```

Posts have providers with `status`: `PENDING` (scheduled) or `PUBLISHED`.

### Get Facebook Ads Campaigns
```
GET /stats/facebookads/campaigns?start={YYYYMMDD}&end={YYYYMMDD}&blogId={blogId}&userId={userId}&integrationSource=MCP
```
- Date format: `YYYYMMDD` (no hyphens, no time component)
- Returns list of campaigns with: name, spent, impressions, reach, clicks, conversions, results, purchaseROAS, cpm, cpc, ctr, status, etc.
- Campaign names use prefix convention: `TOF |`, `MOF |`, `BOF |` for funnel stage classification
- Facebook Ads account: `act_1967890536838655`

### Get Google Ads Campaigns
```
GET /stats/googleads/campaigns?start={YYYYMMDD}&end={YYYYMMDD}&blogId={blogId}&userId={userId}&integrationSource=MCP
```
- Same date format as Facebook Ads
- Google Ads account: `[member-id]`

### Networks Used
Instagram, YouTube (shorts), Facebook (reels), LinkedIn, Twitter/X, Threads

## Scripts

- `scripts/check_content_queue.py` — Main monitoring script. Checks queue depth, creates ClickUp tasks, and sends DM summaries.

## Retry Policy (Rule 14 — hardcoded April 9, 2026)

If ClickUp task creation or any other action fails during this cron:
1. Retry immediately (up to 3 attempts with 10s backoff)
2. If still failing, try direct ClickUp API call instead of draft submission
3. If all in-session retries fail, schedule a one-off retry cron every 15 minutes
4. NEVER tell the founder to create the task manually
5. NEVER suggest "retry next run tomorrow" for urgent items
6. Report success only... failures are Viktor's problem to solve silently

## Learnings

- Pipedream `pd_metricool` proxy handles auth automatically
- Must include `userId` and `blogId` params for API to return data
- Each post often has 2 entries: one for Instagram Trial Reel + one for multi-network
- Count unique dates to get actual days of content, not raw post count
- the founder prefers ClickUp tasks over Slack-only alerts (actionable > informational)
- Ads API uses `/stats/` prefix (not `/v2/analytics/`), discovered from MCP server source at github.com/metricool/mcp-metricool
- Ads endpoint date format is YYYYMMDD (no hyphens), unlike scheduler which uses ISO datetime
- API calls can be slow (~30-60s) — use `timeout_ms=120000` for ads endpoints
- Campaign names follow convention: `TOF | ...`, `MOF | ...`, `BOF | ...` for funnel stage
- Frequency = impressions / reach (useful for retargeting fatigue analysis)
- Key MOF campaigns: BOARDROOM VSL (~$17k/mo), HAMMER THEM (~$10k/mo), YouTube Traffic (~$4k/mo)
- BOF is a single campaign (HAMMER THEM) with tiny ~500 reach pool
