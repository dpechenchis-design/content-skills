# TOF SLO Standard Operating Procedure (via a premium ad scaling mentor)
## Built for Propaganda Machine funnel with Andromeda (Meta's ML layer)
### Source: the founder → a premium ad scaling mentor, April 6 2026

---

## Purpose
Find and scale durable TOF winners fast while killing losers by $35–$50, respecting Andromeda's consolidation and the founder's guardrails.

---

## Architecture
- Single TOF Purchase campaign on **ABO** (Ad Budget Optimization)
- **Three ad sets max:** Broad, Interest Stack, LAL Stack
- Same **25–30 unique creatives** in each ad set
- **MOF separate** and untouched during TOF testing

---

## Pre-Launch Standards
- Attribution: **7-day click**
- Purchase event: fires **only on true thank-you page**
- Hyros CAPI dedup: active via matching `event_id`
- Exclusions applied:
  - 180-day web visitors
  - 365-day engagers
  - All buyers
- Placements **only**:
  - FB Feed
  - IG Feed
  - IG Stories
  - IG Reels
- Placements **OFF**:
  - Audience Network
  - Facebook Reels
  - Threads
  - Explore
  - Search
- Advantage+ creative enhancements: **OFF**
- Naming: includes "TOF" + audience tag + "CONTROL" or clone letter

---

## Creative Standards
- **25–30 unique ads** per ad set
- True diversity in hooks AND angles (not just hook swaps)
- Mix of formats:
  - Talking head
  - Static reels with text
  - Stylized images
  - Podcast clips
  - VO with B-roll
- **5 headlines** and **5 bodies** rotated across the set
- Expect Andromeda to push only 1–3 ads — that's the point

---

## Control Setup
1. Launch original "OPEN A+" ad set at **$500/day** as the control
2. Do **NOT** edit creatives once stable
3. Scale the control **only after 48–72 hours** of stable metrics:
   - CPM ≤ $200
   - CPUC ≤ $18
   - CAC inside **$230–$260** band

---

## Probe Workflow
1. **Duplicate** the control to create a probe ad set (e.g., "E")
2. **Remove** the top 1–3 heavy-reach ads from the prior set
3. **Insert** 1–3 fresh ads
4. Keep everything else identical
5. Set budget: **$300–$500/day**
6. Publish

---

## First-Spend Monitoring
Watch the **first $30–$50** in spend:
- **Kill if:** CPM > $200
- **Kill if:** No unique outbound click by $30
- **Kill if:** CPUC ≥ $18 by $35–$50 with Purchases < 1
- **Pause immediately** — do not wait

### Never resurrect a probe that tripped the early CPM gate
If you want to retry: clone and swap 1–3 different creatives.

---

## Automation Rules

Campaign is ABO or place rules at **campaign level** if needed.

### Two separate pause rules:
- Both use **Lifetime** time range
- Scoped to items with name contains "TOF"
- Excluding "CONTROL" by name

**Rule 1:** Turn off when:
- Lifetime spend ≥ $35
- Purchases < 1
- CPM ≥ $200

**Rule 2:** Turn off when:
- Lifetime spend ≥ $35
- Purchases < 1
- Cost per unique click ≥ $18

### Rule Settings:
- Run continuously every **30–60 minutes**
- Notifications: **ON**
- If platform only supports CPUC (not unique outbound), use CPUC as proxy
- **Do NOT combine CPM and CPUC in one rule with AND logic** (must be separate rules)

---

## Scaling Rules
- **Never scale a probe** — only scale the control or a graduated probe
- After **48–72 hours stability**:
  - ROAS ≥ 0.9 on TOF
  - CAC inside $230–$260
- Increase budget by **10–20% once per day** (mornings preferred)
- If costs rise past guardrails: roll back to last stable spend and hold **24–48 hours**

---

## Graduation Criteria
A probe graduates when:
1. CPM stays ≤ $200 through first **$100–$150** spend
2. CPUC ≤ $18 through first **$100–$150** spend
3. First purchase lands inside CAC guardrails
4. Not a one-off spike

When it graduates:
- **Stop touching** that ad set's creatives
- It becomes a **scaling control** alongside the original

---

## Churn Cadence
- Expect **3–7 probes** to find a keeper
- Tougher pockets: **10–15 probes**
- Cold starts or mid-iteration landing pages: **20+ probes**
- Keep cycling clones:
  - Always removing the last set's top 1–3 heavy-reach ads
  - Always inserting 1–3 fresh creatives
- **Don't fragment structure**
- **Don't edit controls**

---

## MOF Handling
- Leave MOF **unchanged** during TOF probes
- If MOF holds:
  - ROAS ≥ 1.2
  - CPA within CAC guardrails
  - For 48–72 hours
- Then bump MOF budget **10–20%**
- Maintain identical placements and exclusions
- **No Advantage+ enhancements**

---

## Guardrails & Kill Rules

| Condition | Action |
|-----------|--------|
| CPM > $200 in first $35–$50 | **Hard kill** |
| CPUC ≥ $18 at $35+ spend, Purchases < 1 | **Kill** |
| CPM > $200 even if CPUC healthy | **Stop** — delivery tax crushes efficiency |
| CPM healthy but CPUC high | Swap hooks and re-probe |
| CPUC healthy but no outbound clicks by $30 | Pause and re-probe — click quality is fake engagement |

---

## Tracking Hygiene
- Confirm Purchase fires **only on true thank-you page**
- Verify Hyros `event_id` dedup works in Events Manager
- Keep attribution at **7-day click**
- Match ad naming in Hyros for clean reporting
- Do **NOT** fire duplicate events on pre-thank-you steps

---

## Placement Discipline
**Keep:**
- FB Feed
- IG Feed
- IG Stories
- IG Reels

**Exclude:**
- Audience Network
- Facebook Reels
- Threads
- Explore
- Search

Advantage+ creative enhancements: **OFF** (prevents on-the-fly edits that confuse testing)

---

## When to Page-Test
If multiple probes die from CPUC ≥ $18 with CPM < $200:
- **The issue is hook or page**, not audience
- Refresh: headlines, hero, proof blocks, CTA clarity
- Test **1–2 high-impact page changes** at a time
- Do NOT do wholesale redesigns during active probes

---

## Naming Convention

**Campaign:** `TOF | PM | PURCHASES | JH`

**Ad Sets:**
- `TOF | Broad | CONTROL`
- `TOF | Broad | E`
- `TOF | Interest | CONTROL`
- `TOF | LAL | CONTROL`

**Ads:** `Hook–Angle–Format–Version` with date

---

## QA Before Publish Checklist
- [ ] Exclusions applied (180d web visitors, 365d engagers, all buyers)
- [ ] Placements limited (FB Feed, IG Feed, IG Stories, IG Reels only)
- [ ] Attribution: 7-day click
- [ ] Pixel firing Purchase on thank-you page only
- [ ] Hyros dedup: ON
- [ ] Advantage+ enhancements: OFF
- [ ] Name filters aligned with automation rules
- [ ] Budgets set correctly for ABO
- [ ] Ad count: 25–30 unique per ad set

---

## Decision Hierarchy
1. **Kill by CPM first** (delivery tax = wasted money)
2. **Kill by CPUC second** (bad hooks or wrong audience)
3. **Consider creative swaps** (not wholesale changes)
4. **Scale only after stability** (48–72 hours)
5. **Never edit winners**
6. **Re-probe with small swaps**, not full resets (keeps distribution clean)

---

*Respect the rules. Kill fast, scale slow, never touch winners.*
