---
name: propaganda_machine
description: "Use when discussing, analyzing, or optimizing Propaganda Machine SLO funnel ad performance — EVERY time PM numbers come up. DO NOT trigger for non-PM funnels, general ad strategy without PM context, or SLO mockups for clients (use slo_funnel_mockup)."
---

## Propaganda Machine SLO Funnel — Ad Performance Reference

### BENCHMARK STATS (Best Performing Period — Dec 17 2025 to ~mid-Jan 2026)

These are the founder's proven, viable numbers. **Always evaluate current performance against these.**

```
METRIC              BENCHMARK       WHAT IT MEANS
─────────────────────────────────────────────────────────────────
Spent               $36,713         Total ad spend for the period
Impressions         196,675         Total impressions
Reach               36,532          Unique people reached
Clicks              2,052           Link clicks / landing page views
CTR                 5.6%            Click-through rate
Leads               135             Two-step checkout opt-ins
Lead→Customer %     79%             Leads that became customers
Customers           107             Total PM purchases
Net Cash            $34,457         Revenue after refunds/fees
CPM                 $187            Cost per 1,000 impressions
Frequency           5.38            Avg times each person saw ad
CPC                 $17.89          Cost per click
CPL                 $272            Cost per lead
CPA                 $343            Cost per acquisition (customer)
LP Conv%            5.21%           Landing page visitor → customer
Net AOV             $322            Average order value (PM + bumps)
ROAS                0.94            Return on ad spend (front-end)
```

### KEY INSIGHT: High CPMs = Right Audience

The benchmark CPM is **$187**. This is critical context:
- Premium business owners (coaches, consultants, agency owners) are EXPENSIVE to reach
- When CPMs drop significantly below $187, it means Meta is reaching cheap, low-quality audiences
- Low CPMs ($30-60) with low CPC ($3-5) = WRONG audience pocket, not "good performance"
- The RIGHT audience costs more per impression but CONVERTS at 5.21%

### Funnel Structure
- One-page sales page with two-step checkout
- Product: Propaganda Machine ($97)
- Bump: BSL ($47)
- Upsell: SCCS ($97 or $497 tier)
- Target front-end ROAS: 0.94+ (basically self-liquidating)
- Net AOV target: $322

### Current Pixel Setup
- ✅ Purchase standard event + Conversion API (via Hyros)
- ✅ SubmitApplication custom conversion (IG link clicks)
- ✅ Two-step checkout opt-in sent back to Meta via Hyros
- ❓ ViewContent on sales page (needs verification)
- ❓ InitiateCheckout browser pixel (needs verification — may be covered by Hyros)
- ❓ AddPaymentInfo on step 2 (needs setup)

### Full Funnel Event Reporting (Per the agency scaling expert)
Fire standard events at EVERY funnel stage — not just what you optimize for:
1. ViewContent → sales page load
2. InitiateCheckout → email entered (step 1)
3. AddPaymentInfo → payment fields shown (step 2)
4. Purchase → completed purchase (already via CAPI)

### Performance Evaluation Framework

When evaluating PM ad performance, compare against benchmarks:

| Metric | Green (On Track) | Yellow (Watch) | Red (Problem) |
|--------|-----------------|----------------|---------------|
| CPM | $150-220 | $100-150 or $220-300 | <$100 or >$300 |
| CTR | >4% | 2.5-4% | <2.5% |
| CPC | $14-22 | $10-14 or $22-30 | <$10 or >$30 |
| LP Conv% | >4% | 2.5-4% | <2.5% |
| ROAS | >0.85 | 0.6-0.85 | <0.6 |

**CRITICAL:** Low CPM + Low CPC is a RED FLAG, not a green flag. It means wrong audience.

### Creative Cadence (From the founder, April 2 2026)
- Best performance comes from launching 20-25 fresh, diverse creatives
- Mix of image ads (screenshots, product markups, cartoons, diagrams, handwritten, ugly ads) + video (talking heads under 60s)
- Each ad needs 5 unique body copy variations + 5 unique headlines
- Creatives fatigue — need regular refreshes (ideally weekly batches)
- All copy MUST be Meta advertising policy compliant

### Placement Notes — FINAL LOCKDOWN (April 6 2026)
**IG Feed + IG Stories mobile ONLY.** This is the final call after reviewing ALL historical data.

- ❌ ALL Facebook placements killed (Feed, Reels, Profile — all over $200 CPM)
- ❌ ALL desktop placements killed
- ❌ Audience Network, Threads, Explore, Search — OFF
- ❌ IG Reels — removed (the ad expert SOP had it on, but the founder's data shows IG Feed + Stories perform best)
- ✅ IG Feed in-app mobile — keeper
- ✅ IG Stories in-app mobile — keeper
- ❌ Advantage+ creative enhancements — OFF (prevents on-the-fly edits that confuse testing)

**Key data point:** Facebook Reels in-app showed $272 CPM even with purchases — over guardrail. IG Reels ~$155 CPM was borderline. Historical data across all campaigns confirmed IG Feed + Stories are the only consistently profitable placements.

### Campaign Launch Behavior (From the founder, April 4 2026)
- the founder's experience: campaigns EITHER work within hours of launch or they never recover
- If a campaign doesn't hit KPI within the first few hours, it's in the wrong pocket — kill and relaunch
- Don't wait days hoping a bad launch will improve
- The Dec 17 2025 campaign "dominated right out of the gate" and stayed dominant until ~Jan 21
- After Jan 21, steady decline began and never recovered
- Fresh campaign launched April 4 2026: 108 clicks, 0 purchases, $58 blended CPM → killed

### Campaign Structure (Per the agency scaling expert)
- 3 ad sets: Interest Stack, Lookalike 1% Stack, Open targeting
- the expert recommends this split structure (NOT consolidation into 1 ad set)
- a Facebook ads expert recommends consolidating into 1 ad set — different philosophy
- Don't confuse the expert's recommendations with Loomer's

### a premium ad scaling mentor Ad Angle Library (April 2026)

Reference these angles when the founder asks for ad variations, copy, or new creatives.

**BATCH 1 — Core Angles (7)**

1. **Proof-Led ("$294,931")** — Open with the number, contrast no-calls/no-DMs promise. CTA: "Install it for $97 today."
2. **2-Hour Setup** — Lead with timeline, then outcome. "Spend 120 minutes, wake up to buyers who've already decided." Tease the three parts by name.
3. **Objection Elimination** — Use the "engineer belief" line. Promise fewer "I need to think about it" and more "what's next?" 30-day guarantee as safety net.
4. **Gate / 6-7 Figure Only** — Call out team owners burned by setters/closers. Make $97 feel like easiest ops decision of the quarter.
5. **Small Audience, Big Revenue** — Smash vanity metrics. "You don't need reach. You need sequencing." Tie to pre-sell and retargeting engine.
6. **Identity Flip (Sales Manager → Selector)** — "Stop proving. Start approving." Use "first time I speak to a client is after they've paid."
7. **AI Arms Race (2026 Urgency)** — "If your content doesn't sell for you, competitors' does." $97 = moat starter.

**BATCH 2 — Extended Angles (15)**

1. **No-Call High Ticket** — Before/after of setters, closers, DM grind vs clients paying before you speak. Hook: "The first time I talk to a client is after they've paid."
2. **2-Hour Setup, 24/7 Selling** — Time scarcity meets leverage. Tease 3 components: Belief Shift Blueprint, Quick Content System, Retargeting Engine.
3. **Objection Evaporation** — Hit the 7-hour binge concept. Sequencing content kills price, spouse, and timing objections before a call.
4. **Fire Your Pipeline Problems** — "Stop chasing skeptics. Attract pre-sold buyers only." Positioning problem, not sales problem.
5. **Team Reduction Freedom** — "Delete six figures in payroll and keep more profit." Smaller team, fewer meetings, higher margins.
6. **Small Audience, Big Revenue (v2)** — "500 views is enough when they're the right 500." No big audience needed with precise retargeting.
7. **Seasoned Coach Filter** — High-status framing attracts whales, repels beginners. $97 feels like an IQ test.
8. **AI Arms Race (v2)** — Urgency from market reality. Out-published and out-positioned by AI-amplified competitors.
9. **Proof Without Bragging** — "$294,931 last month from content + ads. Here's the mechanism." Mechanism beats claim at market sophistication level.
10. **3-Step Simplicity** — "Say the right things. Publish once a week. Retarget smart." De-complexify. One long-form weekly, fast clipping, binge engine.
11. **From Sales Manager To Selector (v2)** — "Stop convincing. Start selecting." Identity shift, coach becomes prize. Great for founders burned by closer management.
12. **TOF→MOF Sequencing Payoff** — "Most coaches post randomly. We engineer belief in order." Sequencing as the edge that multiplies ad dollars.
13. **Money-Back Confidence** — "Try it for 30 days. Hate it? Keep everything, get refunded." Risk reversal to spike cold traffic conversion.
14. **Before/After Pipeline Math** — "Same ad spend. Different pipeline. More PIFs." Visualize identical spend with sequencing vs typical funnel.
15. **Anti-Setter, Anti-Closer** — "No setters. No closers. No long DMs." Sticky line, then bridge to "content did the heavy lifting."

**BATCH 3 — Named Product Angles (6) + Bundle Closer**

1. **"Offer Optimizer 2.0"** — Fix your offer, fix your funnel. Install the template, stop sounding like everyone else, become the only option by Friday.
2. **"98 Buying Beliefs"** — Kill objections before they show up. Get the 98 hidden beliefs blocking your sales so prospects arrive already convinced.
3. **"Intelligent Influence"** — Sell without pushing. Use modern influence to make buyers arrive at the decision themselves. Sophisticated, not hype.
4. **"AI Propaganda Prompts"** — Never stare at a blank screen again. Drop in prompts, get unlimited hooks and scripts that warm prospects for you in minutes.
5. **"7 Figure Mind Method"** — Tactics fail if your head isn't bulletproof. Install the mindset protocol that keeps you consistent and profitable under pressure.
6. **"Bulletproof Coach Protocol"** — Offer and ads are 1 of 7 levers. Plug the full freedom framework I used to hit 8 figures so nothing breaks when you scale.
7. **Bundle Closer** — $97 gets the system plus six accelerators that remove the three killers of high-ticket growth: unclear offer, weak influence, and inconsistent output.

**Creative Execution Notes (from a premium ad scaling mentor):**
- Short, punchy creatives: 15-45 seconds each
- One claim per ad
- Hard CTA: "Install your Propaganda Machine for $97 today."
- Rotate proof clips, brief screen shares of retargeting structure, and the founder on camera stating claim with calm authority

### TOF SLO Operating Procedure (the ad expert SOP — April 6 2026)

Full SOP: `references/tof_slo_sop_jeremy_ai.md`

**Architecture:** Single TOF Purchase campaign on ABO. 3 ad sets max (Broad, Interest Stack, LAL Stack). Same 25–30 unique creatives in each. MOF separate and untouched during TOF testing.

**Control:** Launch at $500/day. Don't edit once stable. Scale only after 48–72h stable (CPM ≤$200, CPUC ≤$18, CAC $230–$260).

**Probe Workflow:** Duplicate control → remove top 1–3 heavy-reach ads → insert 1–3 fresh → set $300–$500/day → publish. Watch first $30–$50. Kill if CPM >$200, no outbound click by $30, or CPUC ≥$18 by $35–$50 with 0 purchases. Never resurrect a killed probe — clone with new swaps instead.

**Automation Rules (3 rules, all Lifetime, scoped to "TOF" excluding "CONTROL"):**
1. **CPM Kill:** Turn off when spend ≥$35, Purchases <1, CPM ≥$200
2. **CPUC Kill:** Turn off when spend ≥$35, Purchases <1, CPUC ≥$18
3. **Zombie Kill (mid-spend):** Turn off when spend ≥$250–$300, Purchases <1 (catches cheap-traffic ad sets that pass early gates but never convert — e.g. $270 spent, 22 outbound clicks, $0 purchases)
Run every 30–60 min. Never combine CPM + CPUC in one rule with AND logic.

**CPUC vs Unique Outbound Click (CRITICAL):**
- **Unique click** = any unique person who clicked anywhere on the ad (headline, "see more", profile, etc.) — intent sniff
- **Unique outbound click** = subset who actually left Meta to your URL — real traffic
- Meta rules only expose CPUC (not outbound), so kill threshold is CPUC ≥$18 (calibrated to ~$18 outbound benchmark)
- the founder's CPUC benchmarks: ~$12. Unique outbound: ~$18. Do NOT set kill at $12 — that prematurely nukes viable probes

**Scale Rule (Simplified):** Today Purchases ≥1 AND CPA ≤ CAC guardrail → increase daily budget 10% once/day before noon. Don't need Lifetime impressions >8000.

**Scaling:** Never scale a probe. Only control or graduated probes. 10–20% increase/day (mornings). Roll back if guardrails breached; hold 24–48h.

**Graduation:** Probe graduates when CPM ≤$200 and CPUC ≤$18 through first $100–$150 spend, and first purchase lands inside CAC guardrails. Once graduated, stop touching creatives — it becomes a scaling control.

**Churn:** Expect 3–7 probes per keeper. Tough pockets: 10–15. Cold starts: 20+. Keep cycling, don't fragment, don't edit controls. Over time 100+ killed probes in one campaign is normal.

**Simultaneous Probes:** No cap — 5+ at once is fine. Keep 25–30 ads/ad set (don't cram past ~50). If budget tight, stagger in waves of 3–4/day.

**Page Test Trigger:** If multiple probes die from CPUC ≥$18 with CPM <$200, issue is hook or page — not audience. Refresh headlines, hero, proof blocks, CTA. Test 1–2 high-impact page changes at a time, not wholesale redesigns during active probes.

**Decision Hierarchy:** Kill by CPM first → Kill by CPUC → Creative swaps → Scale after stability → Never edit winners → Re-probe with small swaps.

**Naming:** Campaign: `TOF | PM | PURCHASES | JH`. Ad sets: `TOF | Broad | CONTROL`, `TOF | Broad | E`, etc. Ads: `Hook–Angle–Format–Version` with date.

**NOTE on Placement Update (April 6 2026 — SUPERSEDED):** The original SOP included IG Reels as approved. After reviewing ALL historical data in the April 6 full conversation, the founder locked placements to IG Feed + IG Stories mobile ONLY. All Facebook and IG Reels removed. Follow the "Placement Notes — FINAL LOCKDOWN" section above.

**NOTE on CPU Threshold Evolution:** The SOP uses CPUC ≥$18 as the kill threshold (calibrated to ~$18 unique outbound). Later in the April 6 conversation, a premium ad scaling mentor tightened to CPU ≥$12 for the founder's specific probes. Context: the founder's CPUC benchmarks are ~$12, unique outbound ~$18. The $12 threshold was applied when discussing the founder's live data and may be account-specific. The $18 SOP threshold is the general playbook. **Current rules the founder is running: CPU ≥$12.**

### LAL Stack Strategy (a premium ad scaling mentor — April 6 2026)

**Single 1% LAL at 1.6–2.3M = "tight and narrow"** — frequency climbs fast, pocket fatigues quickly.

**Stack multiple 1% LALs from different high-intent seeds:**
- Best clients (backend + frontend buyers)
- All buyers
- High-AOV buyers
- Qualified applications
- 95% video viewers
- Combined estimated size target: 6–10M+

**Size thresholds:**
- Single 1% at 1.6–2.3M = tight
- Relax above 3–4% (7–10M est. in U.S.)
- Prefer stack of 1% seeds over wider single seed
- Don't bet cold budget on one seed — it caps distribution and dies when pocket fatigues

### Current Campaign State (April 6 2026 — End of Day)

**the founder launched a brand-new campaign from scratch** after killing the previous campaign's hog ad set ($971 spend, 0.6 ROAS, CPM 212, CPU $19) and the $238 CPM headline test set.

- **New fresh campaign**: Built from scratch (not duplicated), ABO
- **3 ad sets**: Broad, Interest Stack, Lookalike Stack
- **24 best-performing ads** loaded in each ad set
- **Placements**: IG Feed + IG Stories mobile ONLY (all Facebook and desktop killed)
- **Attribution**: 7-day click
- **Exclusions**: Full (180d web visitors, 365d engagers, all buyers)
- **Audience Network / Advantage+ / Desktop**: ALL off
- **Headline test killed**: New 4.6 headline didn't improve CPMs — abandoned
- **Waiting for $35 gate** on each ad set

**Full April 6 convo reference:** `references/ad_expert_convo_v2_full.md`

### Broken Delivery Diagnosis (a premium ad scaling mentor — April 6 2026)

**What it looks like:** Reach 3, Impressions 66, Frequency 22, CPM $276 at $18 spend. That's not lag — it's broken delivery.

**What causes it:**
- Audience/placements/creative/destination combo creates bad auction math
- Over-narrow pockets or stacked exclusions shrink TAM too hard
- Creative flagged by classifier as low-fit for chosen placements
- Landing page issues (slow load, tracking conflicts, soft-suppression)
- Sparse early signals cause ad set to cling to tiny cohort

**Fix:** Kill immediately. Relaunch clean with same guardrails. Swap creative format (if talking head bricked, try static). Change first 3 seconds and hook. Confirm lander is fast, SSL, no pop-ups, fires Purchase only on true thank-you page.

### Duplicate Strategy (a premium ad scaling mentor — April 6 2026)

| Level | What Happens | When to Use |
|-------|-------------|-------------|
| **Ad level** | Same ad set model, similar spend bias | Tiny tweak, fresh review |
| **Ad set level** | Reset distribution, keep campaign conditioning | Default — broken delivery or new distribution test |
| **Campaign level** | Hard reset, zero legacy | Dead campaigns, messy behavior, truly fresh read |

**CRITICAL RULES:**
- Dead campaigns (off for months, dying when killed) = ALWAYS build fresh campaign from scratch
- "Bad data carryover" from duplication is a myth — what kills you is recreating the same losing creative+lander math
- If campaign has momentum and is inside guardrails → duplicate ad sets inside it to ride conditioning
- If campaign was trending down or shelved → hard reset with new campaign

### ABO Budget Starvation (a premium ad scaling mentor — April 6 2026)

"Daily budget $500" is a CEILING, not a guarantee. Meta paces spend based on predicted cheapest conversions.

**Problem:** One ad set catches early signals → becomes path of least resistance → soaks all delivery → other ad sets get minimal impressions, never hit $35 gate, look "on" but effectively idle.

**Fix:** Kill or hard-cap the "hog" ad set (even if it has purchases but violates guardrails). Then duplicate cheaper CPM/CPU ad sets into a fresh ABO campaign so they can breathe.

**Key insight:** 0.6 ROAS with $971 spend and CPM 212/CPU $19 is NOT a control. "Two sales on $971 with negative profit is not working just because it has purchases." ROAS at low volume can lie; guardrails don't.

### Ad Creative Master Reference (Skill Pack)

For the full consolidated ad creative system (copy frameworks, image templates, visual styles, Andromeda strategy, 5×5 system), see: `copywriting/references/ad_creative_master.md`

This is the client-facing "skill pack" version — contains all universal frameworks that work for any coaching/agency niche. PM-specific materials (benchmarks, angle library, specific prompts) remain in this skill.

### Old vs New Ad Creative Prompts (April 7 2026)

Full file: `references/old_vs_new_ad_prompts.md`

a direct response ad expert / a conversion copywriting expert "Old vs New" comparison framework — 7 ready-to-paste AI image generation prompts customized for PM. Each prompt targets a different angle:

1. **Fire Your Sales Team** — Anti-setter/closer angle
2. **Random Content vs Propaganda** — Content strategy angle
3. **Revenue Roller Coaster** — Inconsistency angle
4. **Burnout & Overwork** — Freedom/lifestyle angle
5. **Objection Evaporation** — Pre-sold buyers angle
6. **$50K+ Spent on Education** — Anti-tactic angle
7. **AI Arms Race** — 2026 urgency angle

Also includes the original blank template for creating new angles. All prompts use 1:1 square format. For IG Stories, request 9:16 instead.

### Launch Velocity — No Penalty (a premium ad scaling mentor — April 6 2026)

Meta doesn't punish velocity. Accounts don't have "memory" of testing slow vs fast. Clean probes with proper guardrails are all that matters. Launching and killing 100+ ad sets in one campaign over time is normal.

### DIAGNOSTIC HISTORY — Complete Variable Map (April 8 2026)

**Context:** Extensive diagnostic conversation with the founder tracing why PM SLO went from 1.1 ROAS (Dec-Jan) to 0.28 ROAS (last week of Mar/early Apr).

**The a coaching client Period (Jan 21 – Feb 7):**
- Jan 20-21: Eddie consulted on ad structure. the founder bought his Meta Ads Essentials course. Call recorded on Fathom (not Fireflies).
- Jan 22: the founder started implementing Eddie's campaign structure. Noted at the time it "argues with what the agency scaling expert is saying works."
- Jan 27-28: Created "aggressive exclusion audiences" per Eddie's advice. Added to all ad sets (pushed back into learning phase).
- Jan 29: Launched 3 new campaigns (LAA1%, interest stack, broad) excluding 180d engagers + web visitors + purchasers to "force pure cold audience." $1,500/day. **THIS is when audience went from mixed to dead cold.**
- Feb 7: Declining results. Eddie acknowledged "scaling dropped your ROAS" and said "I'm having all my clients move away from that ad structure."
- **Mar 13: the founder told Eddie he reverted to the expert's strategy ~Mar 9 and ROAS jumped from 0.5 to 1.26.** His own words: "I can definitively say the the agency scaling expert original strategy is the winner."

**The Rodric/Craig Call (Feb 20):**
- NOT a "pixel reset" call — Craig joined to debug Roderick's situation, which led into event matching discussion
- Automatic event matching: turned OFF → later turned back ON (currently ON with email + phone — the expert validates this)
- Custom events: blocking Meta from auto-creating garbage events (defensive, not signal-reducing)
- URL Genius: identified as firing conflicting pixel events
- Audience Network + Threads: excluded as low-quality placements

**All Variables That Changed Between Working (Dec-Jan) and Now:**
1. Audience structure — mixed warm+cold → dead cold TOF (warm exclusions added Jan 29)
2. Campaign structure — the expert's probe/control → Eddie's restructure → back to the expert's
3. Placements — broader → narrowed (now IG Feed + Stories only — LOCKED)
4. Deduplication — not set up → added (still returning duplicates somehow)
5. Account settings — changed around Jan 21-22 from Eddie's call (exact changes in Fathom recording + IG DM Looms)
6. Ad limit — went from 250 → 1,000 (triggered by $101K spend in Feb)
7. URL Genius — was causing tracking conflicts
8. Various Eddie-era optimizations reverted to the expert's strategy as of ~Mar 9

**Critical Data Points:**
- Half of Dec-Jan buyers were dead cold (verified in ads manager). Dead cold CAN convert on this offer.
- Fresh creatives launched week of Apr 1 — same declining results. Creative fatigue ≠ the primary issue.
- Eddie confirmed Mar 26: "everyone is having same issues" — possible platform-wide algo instability.
- the founder already reverted to the expert's strategy in March and saw 1.26 ROAS briefly before it declined again.

**Pending Test (Apr 8):**
the founder designing a revert test: original audience (no warm exclusions), best placements only, historical winners + new creatives, open + LAA + interest stack. This is the cleanest diagnostic because it reverts the most variables at once.

**Key IG DM Loom Videos (from a coaching client conversation — not yet reviewed):**
- Jan 23: `loom.com/share/488623c6db804f5ea243c536410f138f` (the founder's Loom)
- Jan 26: `loom.com/share/aa6ef4bb99f64f989bfb57338d40d1f2` (the founder update)
- Jan 27: `loom.com/share/c23e9ee23088422bba248587e18c7a1b` (the founder)
- Jan 27: `loom.com/share/4aaaa0df194b4b458414f877f1604db1` (Eddie response)
- Jan 28: `loom.com/share/c3f18f001eff4495b89a0409888b0d4d` (the founder)
- Jan 29: `loom.com/share/61c11589a4384da8b17448392c4e3c3f` (the founder)
- Jan 30: `loom.com/share/6731e57e8c8141aba432f4f6819f7e4f` (Eddie)
- Jan 30: `loom.com/share/12ebd7500a3045379b8e1818dc032ada` (the founder)
- Feb 7: `loom.com/share/8eb230e005e64421965eefee2bb9ac1c` (the founder update)
- Fathom recording: `fathom.video/share/ukqcryGaBL_EhMJJKM1rn5LkDu1iE4RJ` (Jan 21 call)

### DIAGNOSTIC CONVERSATION CORRECTIONS (April 8 2026)

**Theories that were wrong:**
- ❌ "Pixel reset corrupted algo" — there was no pixel reset. Craig joined Rodric's call to debug Rodric's situation.
- ❌ "Automatic event matching OFF reduced signal" — event matching IS on (website matching with email + phone). the expert validates this.
- ❌ "Custom event blocking reduced signal" — blocking prevents Meta from auto-creating garbage events. Defensive, not signal-reducing.
- ❌ "Creative fatigue is the primary cause" — the founder launched fresh creatives week of Apr 1, same results.
- ❌ "Dead cold traffic can't convert on this offer" — half of Dec-Jan buyers were dead cold. Verified in ads manager.
- ❌ "Platform-wide issue explains decline" — the founder rejected this framing: "people are currently crushing it" and "that doesn't put me in a position of power."
- ❌ "Signal degradation from tracking changes" — the tracking changes (event matching, custom events) are correctly configured per the ad expert.

**DO NOT repeat these theories in future conversations.**

### Leah McHenry PM Build-Out — Case Study (April 2026)

**Source:** Loom `loom.com/share/8a3bedccbb804aa1a2fe0937b4678554` — Leah showing her Viktor building out a PM implementation
**Raw notes:** `references/leah_mchenry_buildout_case_study.md`

⚠️ **NOT YET VERIFIED** — This is what *another Viktor instance* produced for Leah. The 6-tab Google Sheet tracker concept and phased ClickUp project is a solid delivery format, but specific settings need the founder's review before being used as a template for other members. Known conflicts with the founder's verified framework flagged below.

**Conflicts found:**
- Placements set to "All (let Meta optimize)" — WRONG per the founder's April 6 lockdown (IG Feed + IG Stories mobile ONLY)
- Budget of "$6-$10/day per ad set" — not from any verified the founder/expert source for MOF/BOF
- "2x per 7 days per ad" frequency cap — unverified specific number
- "Scale by adding content, not increasing budget" — conflicts with the expert's 10-20%/day scaling approach
- "Genius link" for MOF CTA — not from the founder's framework

**Alignments confirmed:**
- Video Views (ThruPlay) objective for MOF/BOF ✅ (per the expert's Forester/VFT)
- One ad set per content piece ✅ (matches the expert's Forester: "one ad set, one content piece")
- BOF = objection-handling, MOF = belief-shifting ✅ (core PM concept)
- 180-day custom audiences from engagement ✅
- "NEVER remove a performing ad" ✅ (aligns with "never edit winners")
- Cost per ThruPlay as primary metric for video campaigns ✅
- Exclude current clients from all retargeting ✅

**Status:** Pending the founder's review before this becomes a reusable member build-out template.

### the agency scaling expert Pixel Conditioning Framework
- Two controls: Messaging (first) → Pixel Conditioning (second)
- If not enough conversions report back fast → random audience swing
- Campaign consolidation: fewer ad sets = more concentrated data per results column
- TAM affects required data volume: smaller TAM = fewer conversions needed for stability
- "Wrong pocket" fix: withhold data or relaunch campaign to force audience switch
- "Right pocket" move: gas it (increase spend while audience is good)


### Verified Meta Platform Changes (March-April 2026)

**These are documented, industry-wide changes that affect ALL advertisers:**

1. **Attribution Redefinition (Announced March 3, Rolling Out March 2026)**
   - Click-through attribution now counts only actual link clicks (not likes, shares, saves, comments)
   - Non-link interactions moved to new "engage-through attribution" category with 1-day window (vs 7-day for click-through)
   - Video engaged-view threshold dropped from 10 seconds to 5 seconds
   - Net effect: Reported CPAs appear 15-30% higher. Some conversions vanish entirely from reporting (non-link click at day 2-7 falls outside both windows)
   - Source: Meta official announcement, confirmed by a Facebook ads expert, Search Engine Land, ALM Corp

2. **Andromeda Algorithm Fully Global (Q1 2026)**
   - Creative-led targeting: algorithm reads creative (images, text, video hooks) to decide who sees ads. Creative IS the primary targeting lever now.
   - Penalizes visually similar ads (cosmetic variations get higher CPMs)
   - Penalizes fragmented account structures (many ad sets with low data)
   - Requires 50+ conversion events per week per ad set to learn effectively
   - Data-starved campaigns (15 ad sets at $100/day) lose algorithmic priority
   - Source: Digital Applied, Zentric Digital, eMaximize

3. **Outcome-Based Optimization (March 2026)**
   - Shifted from auction-based placement optimization to predicting full customer journey value
   - CPMs up 15-40% industry-wide (higher-intent impressions priced at premium)
   - Industry benchmarks: CPM +20% YoY, CPA +8.5%, CPL +20.9%
   - Campaigns optimizing for clicks or landing page views hit hardest
   - Interest targeting categories consolidated (thousands of niche interests removed Jan 15)
   - Source: WARC, Triple Whale (11,000+ e-commerce accounts), Adamigo AI benchmarks

**Impact on the founder's PM specifically:**
- Hyros + CAPI tracking insulates from the worst of the attribution reporting shift
- The 50-event threshold is a real concern at PM's current spend/purchase volume
- Placement lockdown (IG Feed + Stories only) aligns with new model in practice, even though sources say restrictions can hurt
- Creative diversity requirement validates the 20-25 diverse creatives cadence already in place
- The Andromeda creative similarity penalty means 10 ads with different text overlays but same image structure will get punished

4. **GEM Model (Generalist Ads Recommendation Model) — Inside Andromeda**
   - Specific model name for the downstream journey optimization within Andromeda
   - Optimizes for entire customer journey, not just isolated top-of-funnel events
   - Pixel must track full journey accurately — landing page to checkout
   - FBCLID (click ID) must pass through all platforms in the funnel — if stripped between steps, Meta loses matching signal
   - Single unique purchase event per customer required — no stacking upsell purchases as separate events
   - Cross-surface learning: organic content performance now factors into paid ad delivery
   - Source: a coaching client Loom (April 9, 2026), corroborated by our Q1 2026 outcome-based optimization research

### Event Matching Quality (EMQ) — Critical Metric (April 2026)

- Located in Events Manager → Pixel Settings
- Score ranges: Meta reps claim 5.0 is fine — THIS IS WRONG
- Target: 8.0+ for purchase events, ideally 8.5+
- Same threshold applies if optimizing for leads or booked calls
- #1 priority data points: Email + FBCLID (click ID) — must pass through entire funnel
- #2 priority: Phone number, browser ID
- Low EMQ = campaigns collapse under GEM model because Meta can't match the downstream journey
- a coaching client case study: client's EMQ was low because click ID wasn't passing between platforms → fixed → jumped to 9.3 → performance recovered
- **ACTION ITEM:** the founder needs to verify PM's EMQ score in Events Manager. If FBCLID isn't passing through Hyros to the thank-you page, this silently degrades signal quality.

### Hidden Toggle: "Allow Limited Spend to Excluded Placements"

- Found at ad set level, appears AFTER excluding placements
- Meta defaults this to ON — sneaks spend into placements you explicitly excluded
- Must manually toggle OFF in every ad set
- **ACTION ITEM:** Verify this is OFF in all PM ad sets

**What this does NOT explain:**
- the founder's specific Dec→Apr decline (timeline predates March platform changes)
- The Eddie-era structural damage (Jan 21-Feb 7) which was account-specific, not platform-wide
- Why fresh creatives launched Apr 1 didn't recover performance (likely compounding factors)

### a coaching client "Marchageddon" Post Review (April 9, 2026)

**Post:** Circle Boardroom Community | **Loom:** `loom.com/share/5238751e6a2d4a2cb382fc74f04a7ab5` (23 min)

**Verdict: Diagnosis accurate. Prescription conflicts with the expert's playbook.**

Eddie's 4 platform changes are real and verified. His EMQ insight and FBCLID passthrough recommendation are genuinely useful new intel. His campaign setup recommendations (turn off Advantage+ everything, ABO, manual placements) mostly align with the ad expert.

**Where Eddie's strategy conflicts with the ad expert (DO NOT ADOPT):**
- $20/creative micro-budget testing → starves data, conflicts with the expert's 25-30 creatives at $500/day per ad set
- Splitting winning angles into separate ad sets → creates Andromeda-punished fragmentation (the expert: 3 ad sets max)
- "STS Framework" = same structural philosophy that tanked PM in January
- His $27 CPA on ~$51 AOV offer is not comparable to PM's $343 CPA on $322 AOV

**What to adopt from Eddie's post:**
1. Check EMQ score (8.0+ for purchases)
2. Verify FBCLID passthrough in Hyros
3. Verify "allow limited spend to excluded placements" toggle is OFF
4. Confirm only one unique purchase event fires per customer

## Cross-Platform Marketing Analytics

For analysis beyond PM-specific ads (overall marketing performance, channel comparisons, trend analysis), consult `references/marketing_analytics.md`. This framework enables:
- Unified view across Meta ads, YouTube, Instagram, email, and Hyros revenue
- Channel performance comparison matrices
- Funnel flow analysis from impression to revenue
- Creative fatigue detection and spend efficiency audits
- CPA spike diagnosis and anomaly detection
- Dashboard generation with Matplotlib/Plotly charts

**When to use:** the founder asks about overall marketing performance, wants to compare channels, needs a marketing health check, or asks for a data analysis report.

## Delivery Message Rule (Hardcoded April 9, 2026)

When sharing any deliverable with the founder via Slack, the Slack message MUST include a gray context block at the bottom. COMPOSITION ORDER: Build the context block FIRST (✅ prefix per action), then compose the main body, then arrange as [body, context]. This is Rule 0 + Rule 1 in company/SKILL.md. This reminder exists here because complex builds cause rule drift by send time.
