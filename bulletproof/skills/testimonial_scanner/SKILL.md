---
name: testimonial_scanner
description: Use when the testimonial scan cron fires after a Boardroom or Initiation call, or the founder asks to find testimonial clips from recent calls. DO NOT trigger for general Fireflies transcript analysis or non-testimonial call processing.
---

## Overview

After every Boardroom Monday call or Initiation call finishes and gets processed by Fireflies, this system automatically:
1. Detects the new call in `#fireflies` Slack channel
2. Pulls the full transcript via Fireflies API
3. Scans for testimonial-worthy content (wins, praise, excitement, results)
4. DMs the founder the quotes so he can easily search the recording and clip them

## Architecture

### Cron: `/testimonials/scan-calls`
- **Schedule:** Every 3 hours on weekdays (covers post-call Fireflies processing time)
- **Condition:** `scripts/check_new_calls.py` — only runs when new Boardroom/Initiation calls are detected in `#fireflies`
- **Agent model:** claude-opus-4-6 (needs strong reasoning for quote extraction)

### Data Files
- `/work/data/testimonial_scanner/processed_meetings.json` — list of already-processed meeting IDs
- `/work/data/testimonial_scanner/pending_meetings.json` — meetings waiting to be processed (written by condition script)

### What Counts as a Testimonial Snippet

**Boardroom Business Calls (Monday group calls):**
- Wins shared in the "What's some good shit" opening section
- Client results/revenue numbers attributed to the program
- Praise for the founder's advice or the Boardroom community
- "Aha" moments or breakthroughs
- Excitement about events or program features

**Initiation Calls (1-on-1 onboarding):**
- Opening excitement ("I've been watching all your stuff", "I'm so glad I'm here")
- Praise for content/program before the coaching starts
- Specific value they've already gotten
- Emotional reactions to the Boardroom experience

### Key Implementation Notes

1. `pd_fireflies_find_meeting_by_id` returns sentences with text only (no speaker names/timestamps)
2. The `shorthand_bullet` summary includes timestamped sections — use to identify wins sections
3. For Boardroom calls, wins are typically in the first 5-15 minutes after the founder asks "Who's got a win?"
4. For initiation calls, testimonial content is usually in the first 2-5 minutes
5. Use the Fireflies transcript URL so the founder can click through to the full transcript
6. After processing, add meeting ID to processed_meetings.json to avoid re-processing

### Learnings

- Fireflies typically posts to `#fireflies` 3-7 hours after a call ends
- Boardroom Business Calls are Mondays at 3pm ET, usually 2-3 hours long
- Initiation calls are various days, usually 2pm ET, 1-2.5 hours long
- Speaker names ARE available via the GraphQL API but require proxy POST (needs approval)
- The built-in `find_meeting_by_id` action only returns `{text}` per sentence — no speaker attribution
- For testimonials, the exact quote text is what matters most (the founder searches it in the recording)
