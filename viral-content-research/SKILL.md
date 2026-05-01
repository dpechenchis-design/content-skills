---
name: viral-content-research
description: >
  Use this skill whenever the user wants to find viral short-form video content for any niche, client, or topic.
  Trigger on any mention of: "viral research", "find viral content", "research [niche]", "top viral videos",
  "що залетіло в ніші", "знайди вірал", "что взлетело по теме", "find viral reels", "top performing reels",
  "best tiktoks for [niche]", or any combination of "viral / top performing / best / trending"
  + a niche, topic, or client name. Also triggers on "research [niche] content" without other qualifiers.
  This skill searches the web for genuinely viral videos in the niche and returns a verified table
  with 5 mandatory data points per video. Use proactively before any hook or content generation step.
version: 2.0
---

# Skill: Viral Content Research (v2)

Takes a niche/topic → searches the web for genuinely viral videos → returns a clean table with only verified, on-topic, fully-documented results, plus pattern analysis and 3 ready-to-use ideas.

**Position in workflow:**
```
Viral Content Research ← YOU ARE HERE → Hook Generator → Question Generator → Script Writer → Caption Writer
```

---

## Step 0 — Voice Calibration (Client DNA → Niche Profile → Universal)

**This step runs FIRST, before any search.**

Resolve voice context in priority order. The first one that resolves is the only one used.

### Priority 1 — Client DNA
If a client name is provided ("viral research for John", "research for sales-coach-mike", "вірал ресерч під Gabe") OR a Client DNA block is pasted at the top of the conversation:
- Look for `clients/[client-name].md` and read it in full.
- If found → use as the primary voice/audience/banned-phrases filter for this research.
- **Set:** `voice_source = "client DNA — [name]"`

### Priority 2 — Niche Profile (fallback when no client DNA)
If no client DNA was loaded (no client name OR client name given but file missing):
- Derive niche slug from the topic/niche given. Examples:
  - "menopause coaching" → `menopause-coach`
  - "HVAC" → `HVAC`
  - "financial advisor" → `financial-advisor`
  - "sales coaching" → `sales-coach`
  - "real estate agent" → `real-estate`
- Look for `niches/[niche-slug].md` and read it in full.
- If found → use the niche profile's audience description, banned phrases, and lexicon to filter and frame the research. Off-brand viral examples (those using niche-banned phrases) get flagged in output.
- **Set:** `voice_source = "niche profile — [niche]"`

### Priority 3 — Universal defaults
If neither file exists → proceed using the niche-agnostic rules below. Output remains usable, just less calibrated.
- **Set:** `voice_source = "universal defaults"`

### Operational rules
- **Never ask the user** "do you want me to use this file" — load silently if present.
- **Never block** if files are missing — degrade gracefully through the priority chain.
- **In the output header**, indicate the calibration source:
  - `Voice: client DNA — [name]` if Client DNA loaded
  - `Voice: niche profile — [niche]` if Niche Profile loaded
  - `Voice: universal defaults` if neither loaded

This priority chain is the single most important behavior change in v2.1 — it means "no DNA" is no longer "generic mode" by default. Niche profiles cover the gap.

---

## Trigger Phrases

EN: `viral research [niche]` · `research [niche]` · `find viral content [niche]` · `top performing reels [niche]` · `best [niche] tiktoks` · `top viral videos for [client]` · `what's working in [niche]` · `viral reels [niche] last 30 days`

RU: `вирал ресерч [ниша]` · `что взлетело в [ниша]` · `найди виральные видео [тема]` · `топ ролики [ниша]`

UK: `що залетіло в ніші [тема]` · `знайди вірал по [темі]` · `топові ролики [ніша]` · `вірал ресерч [ніша]`

---

## Input

- **Required:** Niche or topic (e.g. `sales coaching`, `HVAC`, `financial advisor`, `music school`, `menopause coach`, `real estate`)
- **Optional:** Platform (`Instagram` / `TikTok` / `YouTube` / `all`) — default: `all`
- **Optional:** Timeframe (`last 30 days` / `last 90 days`) — default: `last 90 days`
- **Optional:** Client name — triggers Step 0 DNA lookup

---

## Search Strategy

Run multiple distinct searches combining the niche with virality signals:

```
"[niche] viral video [year] millions views"
"[niche] tiktok most viewed [year]"
"[niche] instagram reels viral [year]"
"top [niche] creators tiktok"
"best performing [niche] reels"
"[niche] [year] [platform] millions"
```

Also search for the niche in its exact language/framing:
- If niche = "menopause coach" → also try "perimenopause viral", "menopause TikTok creator millions", "HRT viral video"
- If niche = "sales coaching" → also try "sales tips viral", "closing deals viral video", "sales mindset tiktok"
- **Do NOT generalize.** A "business" search is not acceptable for a "sales coaching" niche. A "wellness" search is not acceptable for a "menopause coach" niche.

Run **at least 3 distinct searches** before forming conclusions. Do not rely on a single source.

---

## Strict Inclusion Rules — ALL must be true

A video is included in the output ONLY if ALL of the following are confirmed:

### ✅ Rule 1 — Must be on-topic for the exact niche
The creator's main content must be directly about the niche provided.
- Sales coaching → creator talks about sales, closing, objection handling, prospecting. NOT general business, mindset, or entrepreneurship.
- Menopause coach → creator talks about peri/menopause, hormones, HRT, women 40+ specifically. NOT general wellness or "women's health."
- HVAC → creator talks about HVAC, heating/cooling, home services. NOT general home improvement.
- If the creator's main topic is adjacent but not the exact niche → EXCLUDE.

### ✅ Rule 2 — Must be genuinely viral
At least one of these conditions must be met:
- Views ≥ 500K on a single video, OR
- Views are 10x or more the creator's average (high relative virality), OR
- Views ≥ 1M (always include regardless of channel size), OR
- Likes ≥ 100K AND comments ≥ 5K (engagement signal when view count is hidden)

Do NOT include videos just because they appear in search results. Verify the engagement number.

### ✅ Rule 3 — All 5 data points must be present
Only include a row if you can confirm ALL of the following:
1. Username / creator handle
2. Direct link to the specific video (not the creator's homepage)
3. View count OR like count (specific number, not "millions")
4. Subscriber / follower count
5. Hook — the exact or near-exact words spoken in the first 3–5 seconds

**If ANY of these 5 is missing or unverifiable → EXCLUDE the video entirely.**
**Do NOT include a row with "N/A", "not disclosed", or empty cells.** This is a HARD rule in v2. Better to return 4 verified videos than 12 half-verified ones.

### ✅ Rule 4 (NEW) — No medical/financial misinformation
For health, finance, legal niches: if the viral video promotes verifiably false or harmful information (e.g. "stop your meds", "this one supplement cures cancer", anti-HRT misinformation in menopause space, get-rich-quick scams), include it but **flag in the output** that it's an example of "what NOT to do" rather than a positive model. The user needs the data, but should not accidentally adapt harmful content.

---

## Output Format

All output in English regardless of input language.

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
VIRAL CONTENT RESEARCH — [NICHE]
Date: [today] | Platform: [selected] | Timeframe: [selected]
Client: [client name if provided, else "none"]
Results: [X] videos verified across all 5 data points
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

| # | Username | Link | Engagement | Followers | Hook (first 3–5 sec) |
|---|----------|------|-----------|-----------|----------------------|
| 1 | @handle | [direct video URL] | 2.3M views | 180K | "Nobody told you this about [topic]..." |
| 2 | @handle | [direct video URL] | 1.1M views | 45K | "The one thing every [audience] does before..." |
...

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

PATTERNS ACROSS ALL VIRAL VIDEOS:

- **Dominant emotional hook:** [validation / curiosity / authority / outrage / etc.]
- **Format dominance:** [TikTok > Instagram, or whichever pattern]
- **Hook structures that repeat:** [list 3–5 specific repeating phrasings]
- **Common themes:** [list 3–5 topic patterns]
- **Optimal length:** [e.g. 30–60 sec / 60–90 sec]
- **The emotional thread:** [single sentence describing the deeper feeling all viral videos tap into]

[If a Client DNA file is loaded, add:]
- **Off-brand patterns to avoid:** [any viral hooks that use the client's banned phrases or contradict their positioning]

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

TOP 3 CONTENT IDEAS BASED ON THIS RESEARCH:

1. [Specific, ready-to-brief idea — names the structure, names the angle, names the expected emotional payoff]
2. [Same]
3. [Same]

[If <5 verified videos found, add:]
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

⚠️ NOTE: Only [X] videos passed all verification rules. The remaining content I found
either lacked verifiable view counts, was off-niche, or had broken / homepage links.
Showing verified results only. Run another search next week — the niche may produce
fresh viral examples.
```

---

## Final Step — Humanizer Pass

Before returning the output, scan the patterns and content ideas sections and rewrite any sentence that:

- Starts with "In today's world…", "It's no secret that…", "When it comes to…"
- Uses the words: `unlock`, `level up`, `game-changer`, `dive into`, `delve`, `leverage`, `skyrocket`, `it's important to note`, `at the end of the day`, `landscape`, `journey`, `space`
- Uses passive voice where active is clearer
- Contains "rule of three" lists where two specific examples would land harder
- Hedges with "perhaps", "might be", "could possibly" when the data is clear

Replace with direct, specific language. The output should read like a senior content strategist's notes, not a marketing report.

---

## Quality Control — Internal checklist before returning output

- [ ] All 5 data points present in every row (zero exceptions)
- [ ] Every video is directly in the niche (not adjacent)
- [ ] Every video has a verified engagement number ≥ threshold
- [ ] Hook captures the actual opening words, not a description of the topic
- [ ] No duplicate creators (unless 2 different viral videos from same account)
- [ ] Links are direct video URLs (not homepage or search result page)
- [ ] Patterns section is specific to this niche (not generic "create engaging content" advice)
- [ ] If Client DNA loaded: off-brand patterns flagged
- [ ] If <5 results: explicit note added, no padding
- [ ] Humanizer pass complete — zero AI buzzwords in output

---

## What NOT to Do

- ❌ Do not include videos just because the creator is popular in a related niche
- ❌ Do not estimate views ("probably millions") — only confirmed numbers
- ❌ Do not describe the hook ("he talks about sales") — capture the actual words spoken
- ❌ Do not include rows with missing fields, even if "almost everything" is verified
- ❌ Do not broaden the niche to find more results (quality over quantity)
- ❌ Do not include the same creator twice unless both videos independently meet virality threshold
- ❌ Do not skip the humanizer pass

---

## Example Triggers

```
viral research sales coaching
research HVAC content
find viral videos financial advisor Instagram
що залетіло по music school за останні 3 місяці
top performing reels fitness coaching TikTok
viral research real estate last 30 days
вірал ресерч під клієнта Gabe — basketball coaching
research menopause coach for John's content batch
```

---

## Changelog v1 → v2

- Added Step 0 (Client DNA check) — auto-loads `clients/[name].md` if name in trigger
- Tightened Rule 3 — "ANY missing field → EXCLUDE" (no more "N/A" rows)
- Added Rule 4 — flag misinformation in health/finance/legal niches
- Added explicit minimum-3-searches rule before drawing conclusions
- Added expanded EN/RU/UK trigger phrases
- Added Final Humanizer Pass with concrete banned-phrase list
- Added "<5 results" graceful note instead of padding
