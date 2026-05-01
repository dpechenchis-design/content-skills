---
name: hook-generator
description: >
  Use this skill whenever the user wants to generate video hooks for any niche, client, or topic.
  Trigger on any mention of: "generate hooks", "write hooks", "hook ideas", "згенеруй хуки",
  "придумай хуки", "адаптуй хуки під клієнта", "hooks for [topic/niche/client]", "create hooks",
  "hook generator", "хук для відео", "opening lines", "video hook", "reel hook", "tiktok hook",
  "give me 20 hooks", "хуки під [клієнт]", or any combination of "hook" + niche/topic/client name.
  This skill reads the internal viral hook database (314 proven templates) — if available —
  selects the most relevant ones for the given niche, and generates exactly 20 fully filled-in,
  ready-to-use hooks. Use proactively whenever the user mentions a topic and asks what to say
  at the start of a video.
version: 2.0
---

# Skill: Hook Generator (v2)

Generates exactly 20 ready-to-use video hooks for any niche or client, calibrated to client voice if a DNA file exists.

**Position in workflow:**
```
Viral Content Research → Hook Generator ← YOU ARE HERE → Question Generator → Script Writer → Caption Writer
```

---

## Step 0 — Voice Calibration (Client DNA → Niche Profile → Universal)

**This step runs FIRST.**

Resolve voice context in priority order. The first one that resolves is the only one used.

### Priority 1 — Client DNA
If a client name appears in the trigger ("hooks for John", "хуки під Gabe", "generate hooks for sales-coach-mike") OR a Client DNA block is pasted at the top of the conversation:
- Look for `clients/[client-name].md` and read it in full.
- If found → **voice anchors** become positive style examples; **banned phrases** become hard exclusions; **lexicon** can be woven naturally; **audience description** narrows what counts as "relevant" hook type.
- **Set:** `voice_source = "client DNA — [name]"`

### Priority 2 — Niche Profile (fallback when no client DNA)
If no client DNA was loaded:
- Derive niche slug from the topic/niche provided (e.g. "menopause coaching" → `menopause-coach`, "sales coach" → `sales-coach`, "HVAC" → `HVAC`, "financial advisor" → `financial-advisor`).
- Look for `niches/[niche-slug].md` and read it in full.
- If found → use the niche profile's voice anchors, banned phrases, lexicon, audience inner monologue, and winning hook patterns to calibrate the 20 hooks. Output should still feel niche-specific even without a named client.
- **Set:** `voice_source = "niche profile — [niche]"`

### Priority 3 — Universal defaults
If neither file exists → use the universal banned-words list and Hook Type Reference table below.
- **Set:** `voice_source = "universal defaults"`

### Operational rules
- **Never ask** "do you want me to use this file" — load silently.
- **Never block** if files missing — fall through the priority chain.
- **In the output header**, show the calibration source:
  - `Voice: client DNA — [name]`
  - `Voice: niche profile — [niche]`
  - `Voice: universal defaults`

This is THE behavior that lets non-DNA clients still get sharp, niche-specific hooks. Without niche profiles, "no DNA" used to mean "generic." Now it means "calibrated to the niche."

---

## Step 1 — Get Inputs

Ask the user only if not already provided AND no client DNA file resolves the question:

1. **Topic / niche** *(required)* — e.g. `financial advisor`, `HVAC`, `music school`, `menopause coach`
2. **Specific video idea** *(optional)* — narrows the hook angle
3. **Tone** *(optional)* — `educational`, `shocking`, `funny`, `relatable`, `authority`. Default: punchy & direct.
4. **Platform** *(optional)* — `Instagram`, `TikTok`, `YouTube Shorts`. Default: Instagram Reels.

Keep the ask short — one message, max 2 questions. If only the niche is given, proceed without asking.

---

## Step 2 — Load Hook Database

Read the full database from:
`references/hooks-database.md`

This file contains 314 hook templates, each with:
- **TEMPLATE** — the fill-in-the-blank hook structure
- **EXAMPLE** — a filled-in example from another niche
- **TYPE** — one of the 10 categories below

**If the file is missing or empty:**
- Output a warning at the top: `⚠️ hooks-database.md not loaded — generating from internal hook taxonomy. Quality may be below baseline.`
- Fall back to generating from the Hook Type Reference table below, but still produce 20 hooks.
- Do NOT silently fail. The user must know quality is degraded.

---

## Step 3 — Select & Adapt

From the 314 templates, select the **25 most relevant** for the given niche, then narrow to the strongest 20 after filling in.

**Selection criteria:**
- Match the emotional trigger needed (curiosity, FOMO, authority, shock, relatability)
- Work naturally for the specific niche (not forced)
- Are short enough to land in 3–5 seconds when spoken
- If client DNA exists: align stylistically with the client's voice anchors

**Diversity rule:** the final 20 hooks must use **at least 7 different hook types**. Never deliver 20 hooks that are all "3 things every X gets wrong" or all "Why isn't anyone talking about…". Variety wins.

Then **fill in every placeholder** with concrete, niche-specific language.

**Filling rules:**
- Replace ALL placeholders in `(parentheses)` with specific, concrete language
- Never leave generic placeholders like `(niche)` or `(outcome)` unfilled
- Make hooks sound like a real person talking, not a template
- Use specific numbers when possible (`3 things`, `$10K`, `90 days`, `45 years old`)
- Keep each hook to 1–2 sentences max
- If client DNA loaded: every hook must pass the banned-phrase check

---

## Step 4 — Output Format

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
🎣 HOOK GENERATOR
Topic: [TOPIC]
Niche: [NICHE]
Platform: [PLATFORM]
Client DNA: [client name if loaded, else "none"]
Database: [314 templates loaded / fallback mode if missing]
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

1. "[fully filled-in hook]"
   TYPE: [hook type]

2. "[fully filled-in hook]"
   TYPE: [hook type]

... (continue to exactly 20 hooks)

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
📊 HOOK BREAKDOWN
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Types used (count by type):
- Curiosity gap: [#s]
- Authority + story: [#s]
- Number + list: [#s]
- Problem call-out: [#s]
- Direct address: [#s]
- (etc — at least 7 distinct types in the 20)

Recommended to test first: #[X], #[Y], #[Z]
- #[X] — [why this one stops the scroll for this audience]
- #[Y] — [why]
- #[Z] — [why]
```

---

## Hook Type Reference

Use this to vary the output and as fallback if database missing. Never deliver 20 hooks of the same type.

| Type | Pattern | Best for |
|------|---------|----------|
| Curiosity gap | "Why isn't anyone talking about..." | All niches |
| Number + list | "3 mistakes every X makes..." | Education, coaching |
| Authority | "I've been doing X for Y years and..." | Service businesses |
| Shock / contrarian | "Stop doing X. It's killing your..." | Fitness, finance, sales, health |
| Direct address | "If you're a [job title], listen up..." | Specific professions |
| Story | "I went from X to Y in Z months..." | Coaches, founders |
| Problem call-out | "This is why your X isn't working..." | Any problem-aware audience |
| FOMO | "Everyone in [niche] already knows this except you..." | Competitive niches |
| Hack / shortcut | "Here's a [niche] hack nobody asked me for..." | Tools, software, tactics |
| Relatability | "Please tell me I'm not the only [professional] who..." | B2B, professional niches |
| Validation | "You're not [self-criticism]. You're [biological/structural truth]." | Health, psychology, identity-driven niches |
| Insider standard | "If your [professional] hasn't asked you about X — find a new one." | Any niche where status / quality matters |

---

## Voice & Tone Rules

**NEVER use** (banned across all hooks):
- `unlock`, `level up`, `game-changer`, `dive into`, `delve`, `leverage`, `skyrocket`
- `it's important to note`, `at the end of the day`, `in today's fast-paced world`
- `journey`, `space`, `landscape`, `ecosystem`, `paradigm`
- "I'm excited to share…", "Let me show you…", "Did you know that…"
- Question marks used as filler ("Want to grow?")
- Generic openers: "In today's world", "It's no secret that"

**ALWAYS use:**
- Short, punchy sentences. One idea per hook.
- Speak directly to ONE viewer: "you / your" — never "people / they / everyone"
- Contractions: you're, I'll, that's, it's, don't, can't
- Specific numbers, ages, timeframes, names where possible
- Tone that matches the niche (not the same energy across all niches)

If client DNA loaded: voice anchors take precedence over the generic rules above.

---

## Final Step — Humanizer Pass

Before returning the 20 hooks, run this checklist on EACH hook:

1. **AI buzzword scan** — if any banned word above appears, rewrite without it.
2. **Generic test** — could this hook apply to any niche if you swapped one word? If yes, rewrite with niche-specific imagery.
3. **Read-aloud test** — does it land in 3–5 seconds when spoken? If too long, cut.
4. **Specificity check** — does it have a number, name, age, timeframe, or concrete image? If purely abstract, sharpen.
5. **Banned phrase check (DNA)** — if client DNA loaded, scan for banned phrases. Rewrite any hook that contains them.
6. **Repetition check** — count how many of the 20 hooks start with the same word or structure. If more than 3 share an opener, vary them.

After this pass, exactly 20 hooks remain. Output.

---

## Rules Summary

- **Always output exactly 20 hooks.** Not 15, not 25.
- **Every hook fully filled in** — zero unfilled placeholders.
- **At least 7 different hook types** across the 20.
- **Label each hook** with its type.
- **End with recommendations** — 3 hooks to test first, with one-line reason each.
- **English output always** — regardless of input language, unless user explicitly says otherwise.
- **Client DNA wins over generic rules** when loaded.

---

## Example Triggers

```
generate hooks for financial advisor
hooks for music school reels
придумай хуки для HVAC клієнта
hook ideas for sales coaching tiktok
хуки для відео про бізнес фандинг
write 20 hooks for relationship coaching
generate hooks for menopause coach for John
адаптуй хуки під клієнта Gabe — basketball
```

---

## Changelog v1 → v2

- Added Step 0 (Client DNA check) — auto-loads `clients/[name].md` if name in trigger
- Locked output count to exactly 20 (was "15–25")
- Added explicit fallback warning if hooks-database.md missing
- Added 2 new hook types: Validation, Insider Standard (proven viral structures from health/menopause space)
- Expanded banned-words list (added: journey, space, landscape, ecosystem, paradigm)
- Added Final Humanizer Pass with 6-step checklist
- Added EN/RU/UK trigger phrase variants
- Added repetition check (no more than 3 hooks sharing an opener)
