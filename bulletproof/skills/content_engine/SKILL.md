---
name: content_engine
description: Use when generating YouTube video ideas or analyzing what content topic the founder should create next. DO NOT trigger for writing video scripts, creating thumbnails, or non-YouTube content tasks.
---

# Content Engine — YouTube Video Strategy System

## Purpose
Cross-reference multiple data sources to identify the best next YouTube video for the founder's channel. The goal is to "enter the conversation going on in prospects' minds right now."

## Data Sources (Priority Order)
1. **Fireflies coaching calls** — What Boardroom clients actively struggle with (PRIMARY)
2. **JotForm onboarding forms** — What new prospects walk in with (PRIMARY)
3. **Circle community** — What members discuss (PRIMARY — currently broken, API auth fails)
4. **YouTube long-form performance** — What format/titles/topics work best (SECONDARY — model existing winners)

## Key Parameters
- **YouTube data**: Only reference videos from **July 15, 2025 forward**
- **YouTube Channel ID**: `UC5dI8D9kHWgggHZIb_nBLUg`
- **Long-form only**: Videos > 3min, ignore Shorts
- **Video schedule**: Every Monday at 11:45 AM ET
- **Target**: Currently 1/week, working toward 2/week
- **Format**: Model existing high-performers (specific $ amounts, 25-35min, tactical how-to)

## Integration IDs
- YouTube Channel: `UC5dI8D9kHWgggHZIb_nBLUg`
- Fireflies user IDs: `[member-id]` (the founder), also check other team members
- JotForm BBU Intake: `251414653202143`
- JotForm Boardroom Checkin: `251242459093154`
- JotForm Company Onboarding: `73554374639164`
- JotForm Boardroom Application: `251985423064157`
- Google Drive BP Shared: `0AJQSDBREnHkxUk9PVA`
- Titanium Transcripts Doc: `1UN-cbYeDJL1B3lngbR6aEwh70L3ox5QDco9-xGcXId8`
- Circle Curriculum Folder: `1MJ0VUtRFYy84qXvbrnHUM698l0LKBv6V`

## YouTube Performance Patterns (Jul 15, 2025+)
Best-performing content buckets:
- **"No Sales Calls"**: +19.2 subs/video (3x avg), 5,180 avg watch mins
- **System/Blueprint**: +13.2 subs, 4,015 avg watch mins
- **Ads/Funnels**: +10.5 subs, 3,981 avg watch mins
- **Revenue/$ Amount**: +9.8 subs, 3,145 avg watch mins

Top retention patterns:
- Specific $ reveal + lessons learned → 27% retention
- "Stuck at $X" problem-solve → 28% retention
- Numbered systems/frameworks → 36% retention (HIGHEST)
- Sweet spot: 25-35min duration

## Content Engine Process
1. Pull last 2 weeks of Fireflies coaching call summaries → extract topics, keywords, questions
2. Pull recent JotForm BBU Intake submissions → categorize top challenges
3. (When fixed) Pull Circle community posts → identify active discussion themes
4. Pull YouTube catalog (Jul 15+) → identify gaps and performance patterns
5. Cross-reference: find topics WHERE (coaching demand OR onboarding demand) AND NOT (existing YouTube coverage)
6. Score and rank by: signal strength × performance match
7. Generate 5 ideas with: title, alt titles, hook, format, data justification

## Delivery Format
- Main message: Top 5 ranked ideas with one-line data signal each
- Thread: Full breakdown with hooks, alt titles, format recommendations
- Recommendation: Which to film first + 2x/week pairing

## API Notes
- **YouTube Analytics**: Use `pd_youtube_analytics_api_proxy_get` to `youtubeanalytics.googleapis.com/v2/reports`
- **YouTube Data**: Use `composio_youtube_proxy_get` to `googleapis.com/youtube/v3/videos`
- **Fireflies**: `pd_fireflies_find_meeting_by_id(meetingId)` works; `find_recent_meeting(userId)` returns empty for the founder's ID
- **JotForm**: `pd_jotform_get_form_submissions(formId, max)` works
- **Circle**: ALL API calls fail with unauthorized. Need browser workaround.
- **Google Drive**: `gdrive_list(path)`, `gdrive_google_docs_read(unified_uri)` for transcripts

## Known Issues
- Circle API returns 401 on all endpoints — need browser skill workaround
- Fireflies `find_recent_meeting` returns empty for the founder's userId
- Titanium Transcripts doc is very large — `gdrive_google_docs_read` returns null, `gdrive_download` times out
- YouTube Analytics built-in actions fail (use proxy workaround)

## the founder's Teaching Framework (from Google Drive curriculum)
[Your Company Name] modules:
- Master the Fundamentals (money game levels, understanding the game, money vault)
- Build Your Machine (tracking scoreboards, account structure, focus structure, investment structure)
- Make More Money (money math, offer structure, 3 income levers, income roadmap)
- Make Elite Decisions
- Accelerate Your Growth (millionaire marketing, planning/projecting, savage sales)

Circle Curriculum modules:
- Messaging (ethical messaging, value/authority, targeting/qualifying, avatar/offers, content strategies, frame control, psychological barriers)
- Leads, Sales, Fulfillment, Finance, Leadership, Operations, Productivity, Mental Clearing, Vision

## Cron Schedule
- **Wednesday morning** — delivers fresh ideas before Monday filming deadline
- Gives the founder 4-5 days to decide, prep, and film

## Protocol Transcripts (the founder's Teaching Framework)
Three core documents — these are the actual transcripts of the founder's teachings that the Content Engine should reference for topic alignment and terminology.

### Doc 1: "The Protocol Transcripts" (854 lines)
- **Doc ID**: `1nIJQMElv2KoEpowCCQHKFNjdPdBp8sLckQdPVlgRKdU`
- **Saved**: `references/protocol_transcripts_1.txt`
- **Sections**: Who You Are, How The Mind Works, Scale of Emotion, Polarity, How To Beat Imposter Syndrome, How To Diagnose & Solve Problems: Thinking Time, The Gratitude Accelerator, The Anatomy Of A Victim Mentality
- **Focus**: Mindset, identity, emotional mastery, problem-solving frameworks

### Doc 2: "The Protocol Transcripts (2)" (903 lines)
- **Doc ID**: `1hkx4RUIpOEJWNQGawTyMD-1HD9eSeDg12pVRheJvNQs`
- **Saved**: `references/protocol_transcripts_2.txt`
- **Sections**: The People Matrix (communication, relationship dynamics)
- **Focus**: Communication skills, handling difficult people, sales conversations, client retention

### Doc 3: "7 Figure Profit Protocol Transcripts" (885 lines)
- **Doc ID**: `1nFdQawOuvd7rli4e861rmjLHFIneDpXRoQ-XDLfXfcU`
- **Saved**: `references/7_figure_profit_protocol.txt`
- **Sections**: Introduction to Financial Game, Understanding the Game, Levels of the Money Game
- **Key concepts**: Money Game, Green Dot Money, Clever Profits, FSP, ISOs
- **Focus**: Financial literacy for entrepreneurs, wealth building, money management systems

### How to Use in Content Engine
- Cross-reference video topics against the founder's protocol to ensure videos align with his teaching methodology
- Use the founder's specific terminology (e.g., "Money Game", "People Matrix", "Scale of Emotion") in video hooks
- Identify protocol concepts that haven't been covered on YouTube yet = additional gap opportunities


## Delivery Message Rule (Hardcoded April 9, 2026)

When sharing any deliverable with the founder via Slack, the Slack message MUST include a gray context block at the bottom. COMPOSITION ORDER: Build the context block FIRST (✅ prefix per action), then compose the main body, then arrange as [body, context]. This is Rule 0 + Rule 1 in company/SKILL.md. This reminder exists here because complex builds cause rule drift by send time.
