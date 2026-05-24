---
name: record_month_formula
description: Use when the daily CEO recap cron fires at 5am ET, or the founder asks about yesterday's business activity summary. DO NOT trigger for general business strategy, real-time metrics, or non-daily-recap reporting.
---

## Overview

the founder maintains a "Boardroom Record Month Formula" Google Doc (ID: `1wmIfQScMVHg4fGgA_Tmep5lTJjRnLUFRyV2ciCho3SU`) that captures his winning formula each time he hits a record month. The doc has 6+ tabs, each representing a record month period.

Viktor acts as the founder's "second pair of eyes" — watching everything that happens across the business and keeping the winning formula in front of him.

## System Components

### 1. Daily Morning Recap (5am ET, Mon-Sun)
Cron: `/ceo/daily-recap`

**Data sources to pull from (previous day's activity):**
- `#fireflies` Slack channel — call summaries with overview, notes, and action items
- `#circle-activity` Slack channel — Boardroom community posts and comments
- `#cash` — payments received (Boardroom $2000, BE Membership, Propaganda Machine, etc.)
- `#new-leads` — new lead captures
- `#new-sales` — sales with product and amount
- `#booked-call` — initiation calls booked
- `#assessment` — new assessment submissions
- `#bpe-enrollments` — new enrollments
- `#chargebacks` — refunds/chargebacks
- Record Month Formula doc (latest tab) — for cross-referencing

**Output format — FOUR PARTS:**

### Part 0: The Compass (FIRST THING — before any data)
Added April 6, 2026. the founder requested this to stay grounded on what matters and prevent stress from pulling him off center. This section appears BEFORE any numbers or data. It's a pattern interrupt... not motivation.

**Three components (in this order):**

**1. The Vision (static... same every day)**
One line from the founder's GMP:
> Golf cart to the course with Jordan. Few hours of meaningful work. Total peace.

**2. Two Perspective Anchors (rotating daily)**
Pulled from the founder's GMP principles and operating rules. Rotate through the full set (~18 anchors) so they cycle every ~9 days. Two per day. Use the founder's exact words from the GMP. See `skills/record_month_formula/references/perspective_anchors.md` for the full rotation list.

**3. Non-Negotiables (static... same every day)**
The rules that drift when stress hits. Blunt, impossible to misread:
- No setters. No sales calls. The funnel does the work.
- If it feels heavy, do it MY way or don't do it.
- Least moving parts. Least work. Maximum freedom.
- I'm building this for ME. Not for what the market says I should do.
- I am not hoping this works. I am building something inevitable.

**Important:** The Compass is NOT motivational fluff. It's a grounding layer designed so the founder processes the day's data from center (his plan, his rules, his vision) instead of from reaction. Everything in it is his own words from his GMP.

### Part 1: Yesterday's Recap
- Cash collected with AOV calculation (target ~$280)
- Buyer breakdown with pricing tier analysis
- Circle Boardroom activity (posts, charges, comments)
- Leads & pipeline stats
- Formula alignment check (but DON'T flag no-calls or no-workshops as concerns — those are by design)
- **Big Picture Connection (1-2 lines)** — Tie the day's main data point or priority back to a specific GMP goal. Examples: "62 of 85 Q4 Boardroom target. 73% there with 9 months left." or "SLO produced 4 buyers yesterday. The machine works. Your job today is content capture... not fixing things that aren't broken." This prevents data from feeling disconnected from the plan.

### Part 2: Today's Priorities (CRITICAL — the founder specifically requested this)
the founder wants the recap to keep "the big things top of mind." This section must include:
- **Calendar events today** — pull from Google Calendar
- **Content tasks** — YouTube video recording/editing/scheduling deadlines (publishes Mon 11:45am ET), shorts clipping needed
- **Metricool queue depth** — check if your VA's content schedule is running low
- **Upcoming events this week** — calls, deadlines, mastermind, payroll, etc.
- **Open items** — Circle posts needing replies, open threads, anything he's forgetting
- **Big reminders** — upcoming mastermind, application deadlines, recurring tasks

Pull from: Google Calendar (includes Circle events via sync), Metricool API, open Slack threads, Circle activity, ClickUp tasks

**Calendar filtering rules:**
- Circle events sync to Google Calendar (organizer = `no-reply@community-platform.com`)
- EXCLUDE: "Mindset Call with the community coach" — the founder is NOT involved in this, it's the community coach's session
- INCLUDE: Boardroom Business Calls, Initiation Calls, Mastermind events
- Always show both Google Calendar + Circle-sourced events in one unified view

Ask the founder to validate/add commentary. Log his response for weekly rollup.

### Part 3: 3 Daily Post Ideas (MANDATORY — Added April 5, 2026)
the founder requested that every morning briefing include 3 post ideas for the day. Each idea must:
1. **Tie to a current event** — Something happening in the industry, finance, politics, or culture that's relevant to coaches/agency owners
2. **Include a micro magnet CTA** — A "comment [WORD] below" call to action that triggers ManyChat automation (the coaching scaling expert's framework)
3. **Be ready to post** — Hook written in the founder's voice, FK3 reading level, sounds like he typed it on his phone

This serves three purposes: (a) reminds the founder to post, (b) gives him ideas so he doesn't have to think from scratch, (c) builds engagement and list via comment-driven CTAs.

See `skills/daily_document_posts/SKILL.md` for full post writing rules, micro magnet CTA system, and current event tie-in rules.

### 2. Weekly Formula Alignment Report (Mondays 5am ET)
Part of the daily recap on Mondays — deeper analysis:
- Week rollup: patterns across calls, client feedback trends
- Formula alignment score: what's on track, what's drifted
- Client theme analysis from Circle posts
- Blind spots and recommendations

### 3. Record Month Auto-Tab
When the founder confirms a record month:
- Duplicate the latest tab in the Google Doc
- Pre-fill from tracked daily data
- the founder reviews and edits

## Key IDs & References

### Fireflies
- the founder's userId: `[member-id]`
- All team members: a team member (`[member-id]`), a former team member (`[member-id]`), a team member (`[member-id]`), your VA (`[member-id]`), the community coach (`[member-id]`), the founder (`[member-id]`)
- Best approach: Read `#fireflies` Slack channel for pre-summarized meeting data, then use `pd_fireflies_find_meeting_by_id` for deeper detail on specific calls

### Circle
- Community: [Your Company Name]
- Key space: `boardroom-community`
- Best approach: Read `#circle-activity` Slack channel for all Boardroom posts/comments
- Circle API v1 proxy currently returns unauthorized — use Slack channel instead

### Google Doc Structure (per tab)
1. Numbers (financial metrics)
2. Ads (TOF, MOF, BOF breakdown)
3. Commentary (detailed narrative of what worked)
4. Summary (organized by strategic categories)
5. Big Ideas (core principles)
6. Content Focus (content strategy)
7. "Winning" concepts, quotes & ideas
8. Best performing Content (YouTube, Instagram)
9. Action Items

### Slack Channels for Daily Data
| Channel | Data |
|---------|------|
| `#fireflies` | Call transcripts with summaries |
| `#circle-activity` | Community posts and comments |
| `#cash` | All payments (name, email, offer, amount, type) |
| `#new-leads` | Lead captures (name, email, phone) |
| `#new-sales` | Sales (name, email, product, amount) |
| `#booked-call` | Initiation calls booked |
| `#assessment` | Assessment form submissions |
| `#bpe-enrollments` | New member enrollments |
| `#chargebacks` | Refunds and chargebacks |

## the founder's Instructions (verbatim context)
- "I need you to help me basically keep my winning formula in front of me and help me not deviate too far from it"
- "You can give me what you saw as a recap of what happened yesterday from firefly recordings as well as activity in platforms"
- "Tell me what your recap is of the previous day and then ask me to kind of validate that or add additional commentary"
- "I'd rather not have to explain to you that that call happened"
- "For circle spaces the boardroom community space"
- "I just need you to act like my second pair of eyes that's basically following me around noticing stuff that I might not notice"
- Look at ALL Fireflies calls, not just client-facing
- Gets up at 5am — wants recap at that time

## Learnings

### March 28, 2026 — Major corrections from the founder
After a daily recap, the founder corrected several misunderstandings. These are CRITICAL for all future recaps:

1. **NO SALES CALLS** — The PM + SCCS funnel is a self-liquidating offer. There are zero sales calls anywhere in the model. Never say "without a sales call" as if it's notable — that's the entire design.

2. **AOV is the key daily metric** — Target AOV ~$280 (means buyers getting PM + SCCS). Track and report AOV each day, not just total cash. Pricing breakdown:
   - $97 = PM only
   - $144 = PM ($97) + VSL System order bump ($47) — bump won't show as separate sale
   - $194 = PM ($97) + SCCS ($97)
   - $280+ = PM + SCCS $297 tier (or PM + bump + SCCS)
   - $441 = PM ($97) + SCCS $297 tier + extras
   **NOTE: The order bump is the VSL System (Video Sales Letter), NOT "BSL System." Corrected April 9, 2026.**

3. **Initiation calls ≠ 1-on-1 calls** — These are COMPLETELY different:
   - **Initiation call** = the FIRST call a client ever has with the founder. Happens AFTER full Boardroom enrollment (app → deposit → approval → PandaDoc → onboarding form → then book). A new initiation call means a NEW client is onboarding.
   - **1-on-1 call** = ongoing calls with EXISTING Boardroom clients. These are retention/coaching calls, NOT new pipeline.
   - The `#booked-call` channel does NOT distinguish between initiation and 1-on-1. To tell the difference: check if the person is an existing Boardroom client (grep `#cash` for prior Boardroom payments, check Client Eval sheet). If they're already a client → it's a 1-on-1. If new → it's an initiation.
   - NEVER say "initiation calls booked" when they're 1-on-1s. This makes it look like pipeline is building when it isn't.
   - Don't flag "no initiation calls" as pipeline concern either.

4. **Workshops are intentionally paused** — Since Dec 2025, the founder is testing whether the PM funnel alone replaces workshops as Boardroom conversion mechanism. Don't ask about workshop schedule. It's an ongoing experiment.

5. **Circle charge posts** — Boardroom members post about their "charges" (wins/actions) in Circle. Can cross-reference this for buyer engagement.

6. **The SLO funnel timeline:**
   - Dec 17, 2025: Launched PM funnel
   - Dec 17 – Jan 15: Fully self-liquidating, great momentum
   - February 2026: Record month (momentum from first 30 days)
   - March 1: Raised prices → caused Feb rush
   - March: Tripled from Feb, but funnel has started to slow
   - the founder believes slowdown relates to ad challenges discussed with a Facebook ads expert

7. **Looker Studio is the founder's dashboard** — He'll share detailed stats from there. Don't try to build separate dashboards.

### March 30, 2026 — Recap corrections from the founder
the founder gave stream-of-consciousness feedback on the daily recap. Key corrections:

1. **Boardroom deposits ≠ organic by default** — A Boardroom deposit does NOT automatically mean organic pull. To determine if it's organic, check whether the person already bought a low-ticket product (Propaganda Machine, 7 Figure Mind Method, BSL System, etc.) before their Boardroom deposit. If they came through the SLO funnel first → funnel-driven. If no prior purchases → more likely organic/referral.

2. **Don't list every individual lead by name** — the founder finds it "unnecessary and redundant." Instead: give lead count, source breakdown if notable, and only call out truly significant patterns (e.g., a cluster from one source, a notable lead). No name-by-name roster.

3. **Order bump = VSL System ($47), NOT Self Closing Client System** — The order bump on the Propaganda Machine checkout is the VSL System (Video Sales Letter, $47). The Self Closing Client System is OTO1 (the upsell page AFTER purchase). So:
   - $97 = PM only
   - $144 = PM ($97) + VSL System order bump ($47)
   - OTO1 = Self Closing Client System ($97 or $297 tier)
   - the founder has "pockets of traffic" — some buyers take the whole funnel, some only take PM ($97), some take PM + bump ($144)
   **NOTE: It's VSL (V as in Viktor), NOT BSL (B as in Boy). Corrected April 9, 2026.**

4. **Funnel slowdown is a known frustration** — the founder is actively working on it with a Facebook ads expert, testing different approaches. Don't over-flag it as a concern he isn't aware of.

5. **Chargebacks** — your VA handles chargebacks. Not an emergency. the founder appreciates being notified but don't treat them as fires. Just surface them for awareness.

### Recap tone adjustments
- Don't flag things as concerns when they're by design (no calls, no workshops)
- Focus on AOV and buyer quality over raw buyer count
- The formula is about the FUNNEL working, not about calls/workshops
- the founder wants least moving parts possible, least work possible

### April 9, 2026 — Batch corrections from the founder

1. **Refund ≠ Chargeback** — A refund is when the business voluntarily returns money. A chargeback is when the customer disputes with their bank. These are fundamentally different categories. A refund will NOT appear in `#chargebacks`. Never say "not yet showing in chargebacks" for a refund. Report refunds separately under Cash as a line item (negative). Chargebacks are adversarial; refunds are operational.

2. **Don't hype lead numbers** — 17 leads from one IG post is not "biggest day since tracking." Just report the count and source without superlatives. the founder finds overly optimistic framing inaccurate and unhelpful. One good day from one post ≠ "the content machine is working." Report facts, not narratives.

3. **Don't frame one data point as momentum** — Saying "the content machine is starting to do what the ad machine was supposed to do" after ONE post is inaccurate. Report what happened. Let the founder draw conclusions. The recap should be a sharp COO briefing, not a hype machine.

4. **Cancellation vs signal** — If someone has invoked a cancellation clause, that IS a cancellation. Not a "signal" or "potential exit." Use precise language. Similarly, a deposit refund for someone who never signed the agreement is not a "Boardroom exit" — it's a refunded deposit. Be precise about what actually happened.

5. **Card updates are noteworthy** — If a Boardroom member updates their card on file (like Christian Polk), mention it as notable. It shows engagement/commitment.

6. **Link to threads for action items** — When the recap mentions an action item (flowers, gifts, tasks, open threads), ALWAYS include a clickable Slack thread link. Format: `<https://app.slack.com/archives/CHANNEL/pTIMESTAMP|short description>`. the founder needs to click-and-go, not scroll.

7. **Cross-reference active threads before claiming "pending"** — Before saying a Fireflies transcript or any deliverable is "pending," check the founder's DM threads from the same day. If another thread already processed it (wrote a post, created a PDF, etc.), it's NOT pending. The recap must reflect reality across ALL threads, not just the Fireflies channel.

8. **Proactive Client Eval updates from commentary** — When the founder gives commentary about a client (via voice note, DM, or thread), Viktor should proactively update the Client Eval sheet with relevant notes/status changes. At minimum, tell the founder: "Based on your note about [client], I'm going to update Client Eval with [specific changes]." Then do it. Don't wait to be asked.

9. **Mastermind prep escalation** — In the week leading up to a mastermind (or any major event), the daily recap should actively nudge: "Have you sent communications? Is the agenda ready? Any announcements needed? What do attendees need from you?" Treat it as a countdown with escalating urgency.

10. **1-on-1 vs Initiation detection** — The #booked-call channel uses the same format for both. To distinguish: cross-reference the person's name/email against #cash (prior Boardroom payments), Client Eval sheet, or #bpe-enrollments. Existing client = 1-on-1. New person = initiation. NEVER guess.


## Delivery Message Rule (Hardcoded April 9, 2026)

When sharing any deliverable with the founder via Slack, the Slack message MUST include a gray context block at the bottom. COMPOSITION ORDER: Build the context block FIRST (✅ prefix per action), then compose the main body, then arrange as [body, context]. This is Rule 0 + Rule 1 in company/SKILL.md. This reminder exists here because complex builds cause rule drift by send time.
