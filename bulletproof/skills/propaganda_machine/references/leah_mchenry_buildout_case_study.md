# Leah McHenry PM Build-Out — Case Study (April 8, 2026)

**Source:** Loom video — "Rebuilding My Propaganda Machine Strategy"
**URL:** https://www.loom.com/share/8a3bedccbb804aa1a2fe0937b4678554
**Posted:** Circle Boardroom Community, "What's everyone's tech stack?" thread (comment #100461324)
**Duration:** 2:44

## Context

Leah McHenry runs "Storylords" / Leah McHenry Coaching (music business coaching). She installed Viktor and asked it to help her implement the Propaganda Machine framework for her business.

## What Viktor Built

Viktor created a complete **"Propaganda Machine MOF/BOF Build-Out Tracker"** Google Sheet with 6 tabs, writing all data via `pd_google_sheets_update_rows`. Then helped her organize it in ClickUp.

### Tab 1: BOF Content Plan (28 pieces)
- 6 objection-handling video series (Money, Time, Not Ready, Unique, Burned Before, DIY)
- 4 assumptive close pieces (Inside LL, Is LL Right For You, First 30 Days, Validate Pixel)
- 5 testimonial videos (Elisabeth, $24K story, compilation, Katherine, Son $200K)
- Each piece includes: type, duration estimate, priority level, notes

### Tab 2: MOF Content Plan (50 pieces)
- Content pieces mapped to belief categories
- Each piece marked HAVE ✅ or NEED with priority level
- ~25 existing videos identified as usable as MOF ads immediately
- ~15 new long-form YouTube videos needed for gaps
- Columns: Content title, belief category, have/need status, priority, notes

### Tab 3: Audience Build
- 7 BOF audiences (hottest/closest to purchase)
- 7 MOF audiences (warm/belief-shifting)
- 5 critical SOP rules for audience management

### Tab 4: Tech Setup (23 tasks)
Organized into sections with columns: Task, Platform, Status (CHECK/NEED/Done), Priority, Notes

**PIXEL & TRACKING:**
- Verify Meta Pixel on VSL page (GHL + Meta) → Track: PageView, VideoPlay (25/50/75/95%), ButtonClick
- Verify Meta Pixel on application page (GHL + Meta) → Track: PageView, SubmitApplication, InitiateCheckout
- Verify Meta Pixel on main site (Website + Meta) → All pages: PageView
- Create custom conversion: VSL 75%+ View (Meta Events Manager) → Custom event for VSL video completion
- Create custom conversion: MWM Purchase (Meta + GHL/Stripe) → Track $27 mini-course purchases

**CUSTOM AUDIENCES (all 180-day lookback):**
- T6: VSL Page Visitors → Website custom audience from GHL pixel
- T7: Application Page Visitors
- T8: MWM Purchasers (email upload) → Upload list from GHL/Stripe
- T9: YouTube Engagers → Connected YouTube account engagement
- T10: IG Engagers
- T11: Email Subscribers (upload) → Full list minus LL members
- T12: FB Page Engagers
- T13: Exclusion — Current LL Members → Must exclude from all MOF/BOF

**CUSTOM METRICS:**
- T14: Cost per 95% View (ThruPlay) → PRIMARY metric. Formula: Spend / 95% Video Views. Create in Ads Manager
- T15: Cost per ThruPlay → Secondary metric

**CAMPAIGN STRUCTURE:**
- T16: Create BOF Campaign (Video Views / ThruPlay) → One campaign, multiple ad sets (1 per content piece)
- T17: Create MOF Campaign (Video Views / ThruPlay) → One campaign, multiple ad sets (1 per content piece)
- T18: Verify ManyChat automation for LL keyword → DM keyword → questions → offer doc → application
- T19: Verify LL offer/pricing doc URL → URL doc with LL details, pricing, application link
- T20: Verify LL application + deposit page flow → Application → deposit (refundable) flow

### Tab 5: Campaign Settings (BOF vs MOF comparison)

| Setting | BOF (Closer) | MOF (Setter) | Notes |
|---------|-------------|-------------|-------|
| **CAMPAIGN STRUCTURE** | | | |
| Campaign Objective | Video Views (ThruPlay) | Video Views (ThruPlay) | Both use ThruPlay, NOT conversions |
| Campaign Type | 1 Campaign → Multiple Ad Sets | 1 Campaign → Multiple Ad Sets | Each content piece = its own ad set |
| Optimization | 15-second ThruPlay | 15-second ThruPlay | Optimizes for 15+ second views |
| **BUDGET** | | | |
| Budget per Ad Set | $6-$10/day | $6-$10/day | Start at $6, increase if performing |
| Budget Type | Daily budget (ad set level) | Daily budget (ad set level) | NOT campaign budget optimization |
| Starting Budget (total) | ~$60-$100/day (10 ad sets) | ~$60-$100/day (10 ad sets) | Scale by adding content, not increasing budget |
| **TARGETING** | | | |
| Audience | Custom audiences (Audience Build tab) | Custom audiences (Audience Build tab) | BOF = hottest, MOF = warm |
| Lookback Window | 180 days | 180 days | Maximum lookback |
| Exclusions | Current LL members | Current LL members | Never show to existing clients |
| Audience Overlap | BOF is subset of MOF | MOF includes BOF audiences | Overlap at audience level is fine |
| Geographic | Match TOF targeting | Match TOF targeting | US + Canada or wherever clients are |
| **FREQUENCY & DELIVERY** | | | |
| Frequency Cap | 2x per 7 days per ad | 2x per 7 days per ad | Max 2x/week per specific ad |
| Total Daily Touches | 2-4 per day across all ads | 2-4 per day across all ads | Omnipresence without overwhelm |
| Placement | All (let Meta optimize) | All (let Meta optimize) | Don't restrict |
| **CONTENT RULES** | | | |
| Content Type | Objection-handling shorts (2-5 min) | YT long-form + shorts | BOF = direct objections, MOF = belief-shifting |
| CTA in Content | DM keyword / VSL link / apply | Watch YT video (genius link) | BOF pushes action, MOF pushes consumption |
| New Content Rule | Stack new before removing old | Each YT video = new ad set | NEVER remove a performing ad |
| Content Rotation | Rotate if fatiguing (2-4 weeks) | Evergreen — runs continuously | BOF may fatigue faster (smaller audience) |
| **KEY METRICS** | | | |
| Primary Metric | Cost per 95% View | Cost per 95% View | THE metric. Create in Ads Manager |
| Secondary | ThruPlay Data, Frequency, CPM | ThruPlay Data, Frequency, CPM | Monitor for fatigue |

### Tab 6: SOP Quick Reference
- Core principles and operational procedures condensed into a quick-reference format

## ClickUp Project Structure

Leah organized the build-out into a ClickUp project: **"Propaganda Machine - LL"** under Marketing, with phases:

1. **Phase 1: Setup & Tech** — 9 tasks (pixel verification, audience creation, campaign structure)
2. **Filming Days** — 6 tasks (batch content production sessions)
3. **Campaign Launch & Optimization** — 5 tasks (launch sequence, monitoring, optimization)
4. **Ads** — 2 tasks (ad creation and management)

## Workflow Pattern

1. Viktor asked Leah for context — studied her VSL page, offer docs, existing content
2. Built comprehensive tracker content covering all 6 tabs
3. Asked for approval to write to Google Sheet
4. Wrote all 6 tabs via `pd_google_sheets_update_rows` (×6 operations)
5. Rewrote Master Checklist as final step
6. Leah then organized into ClickUp phases for implementation

## Key Takeaway

This demonstrates Viktor can take the PM framework and fully customize it for any Boardroom member's specific:
- Offer/product (LL = Leah's program)
- Existing content library (identified 25 existing videos usable as MOF ads)
- Tech stack (GHL, Stripe, ManyChat, Meta)
- Business specifics (pricing, audience geography, delivery model)
