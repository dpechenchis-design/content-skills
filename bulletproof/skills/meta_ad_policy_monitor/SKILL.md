---
name: meta_ad_policy_monitor
description: Use when the daily Meta policy monitor cron fires or the founder asks about recent Meta ad policy changes. DO NOT trigger for ad performance analysis (use propaganda_machine) or general Facebook/Meta platform questions.
---

# Meta Advertising Policy Monitor

## Overview
Monitors all 44 Meta Advertising Standards pages on `transparency.meta.com` for policy changes. When a change is detected, analyzes the diff and notifies the founder via Slack DM with:
- What changed
- Whether it affects his coaching/advertising business
- What action (if any) he should take

## Architecture

### Files
- `scripts/pages.json` — Master list of all 44 monitored URLs with slugs and categories
- `scripts/scrape_baseline.py` — Initial baseline scrape (run once)
- `scripts/check_changes.py` — Daily change detection script (compares current → baseline hashes)
- `data/state.json` — Current state: last scrape time + page hashes
- `data/baseline/` — Latest scraped text content for each page
- `data/changes/` — Diff files and daily reports when changes detected

### Cron
- Path: `/meta/ad-policy-monitor`
- Schedule: Daily at 7:00 AM ET (before the founder's workday)
- Type: Agent cron (needs AI to analyze diffs and write Slack summary)
- The agent runs `check_changes.py`, reads the report, and DMs the founder if anything changed

### High-Priority Pages for the founder
These are flagged for extra attention (most likely to affect his coaching business):
1. `ad-standards-intro` — Overview / ad review process changes
2. `fraud-scams-deceptive-practices` — Could flag coaching offers
3. `unacceptable-business-practices` — Income claims, business model rules
4. `discriminatory-practices` — Targeting restrictions
5. `misinformation` — Claims in ads
6. `financial-services` — Revenue/income related ads
7. `health-wellness` — Wellness claims
8. `privacy-violations` — Personal data in ads
9. `account-integrity` — Account restrictions
10. `inauthentic-behavior` — Content authenticity
11. `community-standards` — Broad policy umbrella

### Categories Tracked
- `overview` — Main ad standards page
- `community-standards` — Community Standards overlay
- `fraud-scams` — Fraud, scams, deceptive practices
- `unacceptable-content` — Banned content types
- `restricted-goods` — Restricted products/services
- `objectionable-content` — Objectionable but not banned
- `ip-infringement` — Intellectual property
- `siep` — Political/social issue ads
- `business-assets` — Account-level policies

## How It Works
1. Browser scrapes each page (JS-rendered, can't use plain HTTP)
2. Extracts main content text, computes SHA-256 hash
3. Compares against stored baseline hashes
4. If hash differs → computes text diff, saves it, flags the change
5. Updates baseline with new content
6. Agent analyzes changes and sends Slack DM to the founder

## Manual Re-baseline
If pages seem stale or need a fresh start:
```bash
cd /work && uv run python skills/meta_ad_policy_monitor/scripts/scrape_baseline.py
```

## Learnings
- Meta transparency pages are 100% JS-rendered → must use browser, not HTTP requests
- All 44 pages load reliably with 2-second wait
- Full scrape takes ~3-4 minutes
- Page sizes range from ~3K to ~39K chars
