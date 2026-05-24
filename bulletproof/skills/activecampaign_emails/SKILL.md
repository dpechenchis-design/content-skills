---
name: activecampaign_emails
description: Use when creating, editing, or sending email campaigns in ActiveCampaign. DO NOT trigger for general email questions, Gmail inbox management, or non-campaign email tasks.
---

# ActiveCampaign Email Campaigns

## When to Use
- Writing email campaigns for the founder's [Your Company Name] brand
- Creating draft campaigns in ActiveCampaign
- Duplicating/modifying existing email templates

## API Integration
- Connected via Pipedream: `pd_activecampaign`
- Base URL: `https://your-account.api-us1.com`
- Proxy response wraps in `{status_code, headers, body}` — use `outer.get("body", outer)`

## Creating a Campaign Draft (2-Step Process)

### Step 1: Create the Message (v1 API)
```python
form_params = {
    'api_action': 'message_add',
    'api_output': 'json',
    'format': 'mime',
    'subject': '...',
    'fromname': 'the founder - [Your Company Name]',
    'fromemail': 'support@yourdomain.com',
    'reply2': 'support@yourdomain.com',
    'preheader_text': '...',
    'html': html_content,
    'htmlconstructor': 'editor',
    'p[43]': '43',  # At least one list
}
# POST to /admin/api.php with form-encoded body
# Returns: {"id": "3557", "result_code": 1, "result_message": "Email Message added"}
```

### Step 2: Create the Campaign with Message ID (v1 API)
```python
form_params = {
    'api_action': 'campaign_create',
    'api_output': 'json',
    'type': 'single',
    'name': 'Campaign Name',
    'status': '0',  # 0=draft
    'public': '1',
    'tracklinks': 'all',
    'trackreads': '1',
    'addressid': '1',
    'segmentid': '1123',
    'bounceid': '-1',
    'm[MESSAGE_ID]': '100',  # Link message with 100% send
}
# Add lists: form_params[f'p[{lid}]'] = lid for each list ID
# POST to /admin/api.php with form-encoded body
```

### CRITICAL: v1 API Quirks
- `campaign_create` REQUIRES a pre-existing message ID — won't accept inline HTML
- Use `m[id]=100` format to link message (NOT `messageid=`)
- Lists use `p[id]=id` format
- Always use form-encoded body with Content-Type: application/x-www-form-urlencoded
- Each proxy POST call requires user approval (plan for 2 approval rounds minimum)
- `campaign_list` v1 returns index keys (0,1,2...) NOT real campaign IDs — use v3 API for proper IDs

### CRITICAL: Timezone-Aware Dates
- AC `sdate` fields return timezone-aware ISO strings (e.g. `2026-03-30T10:27:48-05:00`)
- `datetime.fromisoformat()` creates tz-aware datetimes
- **Always use `datetime(YYYY, M, D, tzinfo=timezone.utc)` for comparisons** — naive datetime comparison will crash

### CRITICAL: Always Link to Draft After Creation
- **Dashboard URL format:** `https://your-account.activehosted.com/app/campaigns/{CAMPAIGN_ID}`
- After creating any campaign draft, ALWAYS share the direct link with the founder so he can review/edit/send
- the founder explicitly requested this — never skip it

## Boardroom Email Style Guide

### Campaign Naming Convention
`Full List | BOARDROOM | 10 SEATS | {MONTH} | {sequence_number} | {M.DD.YY}`

### Email Structure (Short Format)
- Greeting: `Hey %FIRSTNAME%,`
- Hook: Personal, intriguing opening (1-2 lines)
- Body: Conversational, uses bold for emphasis
- Bullet points for key results/benefits
- CTA: "Just click here for details" → your-funnel-domain.com/profit
- OR: "Just click here and DM me the word 'Bulletproof'"
- Sign-off: "To a Bulletproof 2026," + "the founder"
- PS: Short urgency line

### the founder's Voice
- Casual, direct, conversational
- Uses "..." frequently for pauses
- Short sentences, not overly polished
- Bold for emphasis on key numbers/phrases
- Specific profit numbers ($1.3M, $279k, etc.)
- Always 17px Roboto font, inline styles
- Same CTA link: https://your-funnel-domain.com/page

### Common Campaign Settings
- From: "the founder - [Your Company Name]" <support@yourdomain.com>
- Reply-to: support@yourdomain.com
- Segment: 1123
- Address: 1
- Lists: 128 lists (see references/list_ids.txt)
- Base message ID: 2152

### HTML Template Approach
- Get HTML from a recent email via GET /api/3/messages/{id}
- Do surgical text replacements (keep all HTML/CSS intact)
- Content lives in `<td id="text_div18165">` block
- Bold text: `font-weight: bold` in span style
- Line breaks: `<br>` tags
- Bullet lists: `<ul>` with styled `<li>` items

## Promotion Playbook Integration

This skill handles the *execution* of email campaigns in ActiveCampaign. For *which* sequence to use and *when*, see the Promotion Playbook:

- **Promotion Playbook** (recommendation engine, cash campaigns, checklists): `copywriting/references/promotion_playbook.md`
- **Sequence Library** (all 7 Bulletproof sequences with full breakdowns): `copywriting/references/sequence_library.md`

### The Demand Arc (formerly: 10-Story-Based Email Framework)

Use this sequence for demand creation between program close and next promotion (2-3 weeks before sales emails).

**Key rule:** NO selling. Only demand creation.

**5 Belief Shifts × 2 Emails Each:**
1. "I'm seen" → The Mirror + The Diagnosis
2. "My current path is wrong" → The Villain + The Cost
3. "There's a better way" → The Reframe + The Origin
4. "It could work for me" → The Student Mirror + The Simplifier
5. "I want this now" → The Vision + The Open Loop

Full breakdown: `references/10_story_email_framework.md`

## References
- `[skill-reference]` — all 128 list IDs
- `[skill-reference]` — full 10-story email framework
- Previous boardroom campaigns: Dec 2025 (2728-2734), Jan 2026 (2739-2743), Feb 2026 (2749-2750), Mar 2026 (2754-2757)

## ⚠️ CRITICAL: Visual Editor vs Code Editor Limitation

**API-created emails open in "code editor" mode** — NOT the visual drag-and-drop editor.
- AC's visual editor uses `ed_version=2` + `ed_instanceid` (a server-side design instance)
- The API can only create `ed_version=1` (code editor) messages — there is NO API to create editor instances
- If the founder switches between editors in the AC UI on an API-created email, Cloudflare may block the request
- `campaign_copy` v1 endpoint exists but returns "not authorized" for our API key

### Hybrid Workflow (Recommended)
1. the founder duplicates the campaign in AC UI (⋯ menu → Duplicate — 5 seconds)
2. He gives the new campaign ID (from URL)
3. Viktor edits the message content via API (preserving visual editor format)
4. This keeps `ed_version=2` and the editor instance intact

### Fallback: Full API Creation
If the founder doesn't want to duplicate manually:
1. Create via API as documented below (code editor mode)
2. Warn the founder not to switch to visual editor — edit in code editor only
3. The rendered email is identical either way

## Duplication Workflow (Preferred by the founder)
When the founder asks for a boardroom email "like last time":
1. Don't rewrite from scratch — duplicate the closest existing email
2. Fetch the source message HTML via `GET /api/3/messages/{id}`
3. Do **surgical find/replace** on dates and minimal context only
4. Keep everything else identical (formatting, CTA, bullet points, etc.)
5. Create message → create campaign → **share the dashboard link**

### Key Reference Emails by Type
- **"Closing tomorrow" / urgency:** Message 3550 (Feb 28 — "Price increases tomorrow!")
- **"Last day" / final:** Message 3539 (Jan 31 — "[Ends Tonight] 2 seats left!")
- **"Days left" / countdown:** Message 3557 (Mar 26 — "4 days left")
- **"Seats left" / scarcity:** Message 3536 (Jan 29 — "[2 Seats Left]")
- **"Who this is for" / qualifier:** Message 3557 (Mar 26)


## Delivery Message Rule (Hardcoded April 9, 2026)

When sharing any deliverable with the founder via Slack, the Slack message MUST include a gray context block at the bottom. COMPOSITION ORDER: Build the context block FIRST (✅ prefix per action), then compose the main body, then arrange as [body, context]. This is Rule 0 + Rule 1 in company/SKILL.md. This reminder exists here because complex builds cause rule drift by send time.
