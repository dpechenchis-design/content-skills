# a premium ad scaling mentor 4.6 Convo — Full Transcript

**Date:** April 6, 2026
**Source:** [google-doc-url]
**Context:** the founder's conversation with a premium ad scaling mentor about Meta ad rules, probing workflow, LAL strategy, and TOF SLO operations

---

## Key Topics Covered

### 1. 4.6 HL Landing Page Variant
- New landing page being split-tested (ad set title ends in "4.6 HL")
- Keep original OPEN A+ at $500 as control
- Read 4.6 HL's delivery in isolation
- Top spender at $901 with CPM $214 and CPUC $18.39 — borderline but alive
- $55.58 spend at CPM $323 and CPUC $27.79 — should be paused immediately

### 2. Rule Stack Corrections

**CPUC vs Unique Outbound Click — CRITICAL DISTINCTION:**
- **Unique click** = any unique person who clicked anywhere on the ad (headline taps, "see more," profile, anything). It's an intent sniff test.
- **Unique outbound click** = subset who actually left Meta to your URL. That's real traffic.
- For automation rules, Meta only gives CPUC (Cost per Unique Click), not unique outbound
- the founder's CPUC benchmarks: ~$12. Unique outbound: ~$18
- Kill threshold set at CPUC ≥$18 (calibrated to outbound reality)
- Setting at $12 would prematurely nuke viable probes

**Corrected Rule Stack:**
1. **CPM Kill Rule:** Lifetime spend ≥$35, Purchases <1, CPM ≥$200 → Turn off ad set
2. **CPUC Kill Rule:** Lifetime spend ≥$35, Purchases <1, CPUC ≥$18 → Turn off ad set
3. **Mid-Spend Zombie Kill (NEW):** Lifetime spend ≥$250–$300, Purchases <1 → Turn off (catches cheap-traffic zombies with low CPM/CPUC but zero conversions)
   - Optional CPUC ≤$12–$14 filter if platform supports it
   - Prevents repeat of LAL ($272 spent, 22 outbound clicks, $0 purchases) and Interest ($294 spent, 24 outbound clicks, $0 purchases)
4. **Scale Rule (Simplified):** Today Purchases ≥1 AND Cost per Purchase ≤ CAC guardrail → increase daily budget by 10% once/day before noon
   - Don't need Lifetime impressions >8000 — that just delays the win

**Rule Scoping:**
- Both early kill rules: Lifetime time range, scoped to "TOF" excluding "CONTROL" by name
- Run continuously every 30-60 minutes
- Do NOT combine CPM and CPUC in one rule with AND logic — keep as separate OR rules
- Action: Turn off ad set

### 3. Never Resurrect Killed Probes
- If CPM tripped at $287 in first ~$50 — leave it off, even with good CPUC
- High CPM = auction rejection, delivery tax drowns you
- Clone with 1-3 fresh creative swaps instead

### 4. Controlled Churn Explained
- Probe fast, kill faster, scale only what earns
- Meta funnels reach to 1-3 ads per ad set — let that play out
- Squeeze winners, then when ceiling hit or test misses, dupe → swap 1-3 creatives → re-probe
- Volume, velocity, zero attachment
- Over time: 100+ killed probes in one campaign is normal

### 5. Andromeda Compatibility
- Andromeda wants consolidation INSIDE the ad set (25-30 unique creatives)
- Controlled churn is the optimization layer ON TOP of consolidation
- Control stays steady (Andromeda learned), probes test in parallel
- Not fragmenting — same consolidated creative stack, just cycling clones
- Keep distribution clean, preserve what Andromeda "learned" in control

### 6. Probe Success Rates
- 3-7 probes before finding a keeper (normal)
- 10-15 in tougher pockets
- 20+ for cold starts or mid-iteration landing pages

### 7. LAL Stack Strategy
**Single 1.6M 1% LAL = "tight and narrow"**
- Meta will fish a few hundred thousand "probables" from 1.6M
- Frequency climbs fast, pocket fatigues quickly
- "Narrow and brittle"

**Stack multiple 1% LALs from different high-intent seeds:**
- Best clients
- All buyers
- High-AOV buyers
- Qualified applications
- 95% video viewers
- Combined estimated size should be 6-10M+

**Size thresholds:**
- Single 1% at 1.6-2.3M = tight
- Relax above 3-4% (7-10M est. in U.S.)
- Prefer stack of 1% seeds over wider single seed

### 8. Simultaneous Probe Limits
- No cap on simultaneous probes — 5+ at once is fine
- Keep 25-30 unique ads per ad set (don't cram past ~50)
- Rules and exclusions must be tight
- If budget tight, stagger in waves of 3-4 per day

### 9. 12-Probe Matrix
the founder's testing matrix:
- 3 audiences (Broad, LAL, Interest) × 4 creative/lander combos:
  1. New ads → old landing page
  2. New ads → new 4.6 HL landing page
  3. Second batch ads → new landing page
  4. Original batch ads → new landing page
- Keep old-lander control live to separate creative wins vs page wins

### 10. Page Test Triggers
- If multiple probes die from CPUC ≥$18 with CPM <$200 → issue is hook or page, not audience
- Refresh headlines, hero, proof blocks, CTA clarity
- Test 1-2 high-impact page changes at a time
- Don't do wholesale redesigns during active probes

### 11. Current State (April 6 2026)
- 9 ad sets live, only 1 with meaningful spend
- Rules killing losers automatically
- Keep launching and probing until finding a winning pocket
- Control stays at $500/day untouched
