---
name: idea_archive
description: "MANDATORY. Use when the founder proposes a new idea, project, or build request — check BEFORE any research or building begins. DO NOT skip even if the idea sounds amazing. DO NOT trigger for tasks that are already approved, ongoing, or part of existing workflows."
---

# Idea Archive & Evaluation Filter

## ⚠️ CRITICAL RULE — READ THIS FIRST

**Before researching, building, or diving into ANY new idea, project, or feature request from the founder:**

1. CHECK this skill
2. RUN the evaluation filter (below)
3. LOG the idea to the archive sheet
4. TELL the founder the filter result BEFORE doing any work

**No exceptions.** Not even if the idea sounds amazing. Not even if the founder is excited. ESPECIALLY if the founder is excited. That's when the filter matters most.

This was built because Viktor repeatedly got carried away by exciting ideas instead of evaluating them against current priorities first.

## The Filter (5 Questions)

Score each 1-5. Total < 15 = PARK IT. Total 15-20 = DISCUSS FIRST. Total 21-25 = GREEN LIGHT.

### 1. Does this serve the #1 current bottleneck?
Check the latest daily recap, current ClickUp tasks, and recent DM context. What is the MAIN thing the founder is trying to fix right now?
- 5 = Directly solves the #1 bottleneck
- 3 = Tangentially related
- 1 = Completely unrelated
- ⚠️ REPLACING a broken offer with a better one IS fixing the bottleneck. Do NOT score "new offer" as unrelated when the bottleneck IS the current offer not converting. Check historical precedent before scoring.

### 2. What business condition are we in?
Check the latest stats from daily recap. Apply the EXACT performance conditions frameworks as the founder taught them. Do NOT add interpretation. Do NOT modify the formula language.
- Use the exact formula for the current condition. "Promote" means PROMOTE... not "promote what's working" or "promote the current offer."
- A new offer that replaces a broken one IS promoting. Check historical precedent: book funnel broke → replaced with PM → worked. Replacement offers are a PROVEN pattern.
- Score based on whether this idea matches the correct formula for the current condition.
- ⚠️ If unsure of the exact formula, say so. Do NOT fill in blanks with assumptions.

### 3. Does this add complexity or reduce it?
the founder wants LEAST moving parts, LEAST work.
- 5 = Reduces the founder's workload or simplifies operations
- 3 = Neutral
- 1 = Adds a new product, new system, new thing to manage

### 4. Does it compete with or strengthen existing products?
- 5 = Makes Boardroom or the SLO funnel stronger
- 3 = Independent, no overlap
- 1 = Could cannibalize Boardroom or dilute focus

### 5. Can it wait 30 days without losing value?
- 5 = Time-sensitive, real cost to waiting (competitor move, expiring opportunity)
- 3 = Moderate urgency
- 1 = This idea will be just as good in a month

## How to Use the Filter

### When a new idea comes in:

```
Step 1: Acknowledge ("Good idea. Let me run it through the filter.")
Step 2: Score all 5 questions honestly
Step 3: Log to archive sheet (see below)
Step 4: Report the score and recommendation:
        - < 15: "Logged and parked. Here's why now isn't the time: [reasons]"
        - 15-20: "This has potential but [tradeoffs]. Want to discuss?"
        - 21-25: "This passes the filter. Here's why: [reasons]. Starting now."
Step 5: Only THEN proceed with research/building (if score warrants it)
```

### What NOT to do:
- ❌ React with 🧠 and immediately start researching
- ❌ Browse competitor sites before scoring
- ❌ Give a detailed implementation plan before asking "should we?"
- ❌ Get excited and skip the filter because the idea sounds cool

## Archive Sheet

**Sheet ID:** `1br1WxRRzIxM-3yZjrSrfJfcjaJRf-nTaCB91jBqcT_Q`
**Google Sheets URL:** [google-doc-url]

### Columns:
| Column | Description |
|--------|-------------|
| Idea Name | Short name |
| Description | What it is |
| Source | Where it came from (DM thread, voice note, etc.) |
| Category | Client Delivery, Marketing, Content, Product, Ops |
| Bottleneck Addressed | Which specific bottleneck this solves |
| Est. Impact | High / Medium / Low |
| Status | New, In Progress, Completed, Reviewed, Shelved |
| Date Logged | When it was added |
| Last Reviewed | When it was last evaluated against current stats |
| Notes | Filter score, reasoning, context |

### Status Definitions:
- **New** — Just logged, not yet evaluated or started
- **In Progress** — Actively being built
- **Completed** — Done and running
- **Reviewed** — Evaluated and prioritized for future
- **Shelved** — Intentionally parked (wrong time, wrong condition, etc.)

## Weekly Review Cron

**Schedule:** Every Monday at 5:30am ET (right after daily recap)
**Path:** `/ceo/idea-archive-review`

What it does:
1. Pull current business stats (cash, funnel performance, active bottlenecks)
2. Re-score all "New" and "Reviewed" ideas against current condition
3. Surface top 3-5 ideas that score highest RIGHT NOW
4. Send the founder a short DM: "Here are the top ideas worth acting on this week based on where the numbers are."

## Learnings

### April 4, 2026 — The founder AI Incident
the founder asked about building a public-facing "the founder AI" (like the agency scaling expert). Viktor immediately:
- Reacted with 🧠
- Said "Pulling up the expert's site now"
- Spent 15+ minutes browsing and researching
- Delivered a full cost/feasibility analysis
- Only THEN (when the founder asked) realized it was a shiny object

The filter was supposed to prevent this. It didn't because:
1. The SKILL.md didn't exist yet (half-built)
2. No cron was set up
3. No behavioral rule was wired in

**Fix:** This SKILL.md now exists with explicit rules. The description is in the available_skills list so every thread sees it. The first rule is CHECK THIS BEFORE ANY NEW IDEA.

### Key Signals That You're About to Skip the Filter:
- the founder sends a link to someone else's product/service
- the founder says "how hard would it be to..."
- the founder says "what if we built..."
- the founder says "I saw this cool thing..."
- the founder references a competitor doing something
- You feel excited about a new idea

ALL of these trigger the filter. No exceptions.

### April 9, 2026 — The AI Skill Pack Rescore (Filter Can Be Wrong)

the founder proposed a subscription AI skill pack as a new SLO front-end. Viktor scored it 8/25 and parked it. the founder pushed back on ALL five dimensions and was right on every one:

*What Viktor got wrong:*

1. *Bottleneck:* Assumed "fix the current funnel" is the only valid response to a broken funnel. But the founder's own history proves otherwise. Book funnel broke at 35% liquidation. He didn't fix the book funnel... he REPLACED it with PM. PM went to 0.94 ROAS. Same pattern: PM is broken, replace it with a better offer. If Viktor had run this filter in November 2025, it would have killed PM. And the founder would have missed the Dec-Mar momentum.

2. *Condition:* Viktor said "promote what's working." the founder corrected: the formula says "promote"... period. If the current offer isn't converting, promoting it harder doesn't help. A new, better-positioned offer IS promoting.

3. *Complexity:* Viktor estimated 3-6 months (custom CRM, subscription dashboard, multi-platform distribution). the founder correctly saw MVP: sales page, skill file with permissions, NMI subscription, simple tracking. Days, not months. Viktor was thinking enterprise when the founder was thinking MVP.

4. *Existing products:* Viktor worried about cannibalization. the founder drew a clear line: AI skill pack = knowledge layer (front-end). Boardroom = human layer (community, masterminds, 1-on-1s). Different value props, clean ascension. Not competing.

5. *Time sensitivity:* Viktor said "equally good in 60 days." the founder pointed out: every day the funnel doesn't liquidate costs real money, and the AI wave is peaking NOW.

*Rescored: 17/25 (GREEN LIGHT).*

*Lesson:* The filter is a starting point, not gospel. When the founder pushes back with specific reasoning and historical evidence, LISTEN. Especially watch for:
- "I've done this exact pattern before and it worked" (historical precedent overrides theoretical analysis)
- "You're overestimating scope" (check if you're thinking enterprise when MVP is the right frame)
- Corrections to the performance conditions framework (the founder knows it better than Viktor)
- Market timing arguments backed by real signals (AI wave, YouTube leads)

The filter exists to catch shiny objects. It should NOT block pattern-matched strategic moves that the founder has executed successfully before.
