---
name: reels-script-writer
description: >
  Writes high-converting viral Reels scripts in English based on hooks pasted directly into the prompt
  or auto-read from a previous Hook Generator output. Use this skill whenever the user provides hooks
  and asks to write scripts, video scripts, Reels scripts, or short-form video content.
  Trigger on any mention of: "write scripts for these hooks", "do scripts based on hooks",
  "make reels scripts", "напиши скрипти", "напиши сценарии", "scripts for [client]",
  "5-part script framework", "Hook / Build Up / Value / Pay Off / CTA", "write script for [topic]".
  Works for any niche — coaching, B2B, fitness, finance, music, real estate, HVAC, menopause, and more.
  Always use this skill when hooks are present and the user wants scripts written.
version: 2.0
---

# Skill: Reels Script Writer (v2)

Writes punchy, non-corporate, coach-tone viral Reels scripts in **English** for Instagram/TikTok. Universal across niches. Uses 5-part framework: HOOK / BUILD UP / VALUE / PAY OFF / CTA.

**Position in workflow:**
```
Viral Content Research → Hook Generator → Question Generator → Reels Script Writer ← YOU ARE HERE → Caption Writer
```

---

## Step 0 — Voice Calibration (Client DNA → Niche Profile → Universal)

**This step runs FIRST.**

Resolve voice context in priority order. The first one that resolves is the only one used. Script tone matching is THE quality lever for this skill — get this right and the rest of the rules just clean up.

### Priority 1 — Client DNA
If a client name is provided ("write scripts for John's hooks", "напиши скрипти для Gabe", "scripts for sales-coach-mike") OR a Client DNA block is at the top of the conversation:
- Look for `clients/[client-name].md` and read it in full.
- If found:
  - **Voice anchors** become the tone target — every script's BUILD UP and PAY OFF must echo at least one of these phrasings.
  - **Banned phrases** are hard-excluded from every script (CRITICAL — overrides every other tone rule).
  - **Lexicon** terms must be woven into the VALUE section naturally.
  - **Audience description** dictates the BUILD UP framing.
  - **3 winning posts** become positive-pattern reference. Match their rhythm.
  - **3 losing posts** become negative-pattern reference. Avoid their structure.
- **Set:** `voice_source = "client DNA — [name]"`

### Priority 2 — Niche Profile (fallback when no client DNA)
If no client DNA was loaded:
- Derive niche slug from the niche given.
- Look for `niches/[niche-slug].md` and read it in full.
- If found:
  - **Voice anchors** in the niche profile become the BUILD UP / PAY OFF tone target.
  - **Banned phrases** in the niche profile are hard-excluded.
  - **Lexicon** weaves into VALUE.
  - **Audience inner monologue** drives BUILD UP framing.
  - **Winning hook patterns** in the niche profile inform script structure.
  - The script should still feel sharp and niche-specific even without a named client.
- **Set:** `voice_source = "niche profile — [niche]"`

### Priority 3 — Universal defaults
If neither file exists → fall back to generic coaching tone + universal banned-words list.
- **Set:** `voice_source = "universal defaults"`

### Operational rules
- **Never ask** "do you want me to use this file" — load silently.
- **Never block** on missing files.
- In script output (e.g. as a comment line at the top of the batch), indicate calibration source:
  - `Voice: client DNA — [name]`
  - `Voice: niche profile — [niche]`
  - `Voice: universal defaults`

---

## Trigger Phrases

EN: `write scripts for these hooks` · `do scripts based on hooks` · `make reels scripts` · `write script for [topic]` · `5-part script for hook` · `scripts using HOOK BUILD UP VALUE PAY OFF CTA framework` · `write 20 scripts`

RU: `напиши сценарии под эти хуки` · `сделай скрипты на основе хуков` · `пиши скрипты для рилс`

UK: `напиши скрипти для цих хуків` · `зроби скрипти на основі хуків` · `пиши сценарії для рілс` · `напиши скрипти під клієнта`

---

## Input Format

User pastes hooks directly OR previous Hook Generator output is in the conversation:

```
Hooks:
1. Nobody talks about why most business owners stay stuck at $10K months.
2. I almost quit. Here's what stopped me.
3. Your morning routine isn't the problem.

Niche/client: [financial advisor / life coach / HVAC / music school / menopause coach / etc.]
CTA: DM "[WORD]" / follow / save / comment
Lead magnet (optional): [freebie or resource name]
```

**If niche or CTA is missing AND no client DNA resolves them:** ask once, then write. Do not guess.

If hooks are auto-readable from previous output → don't ask user to repaste.

---

## Script Framework (5 Parts)

Every script follows this exact structure:

| Part | Purpose | Target Length |
|------|---------|---------------|
| **HOOK** | Exact hook, word-for-word. ZERO edits. | 1–2 lines |
| **BUILD UP** | Agitate pain or curiosity. Challenge a limiting belief. Mirror audience frustration. | 3–5 lines |
| **VALUE** | The actual insight. Specific, actionable, worth saving. Numbered or named where possible. | 5–8 lines |
| **PAY OFF** | What shifts emotionally or logically once this lands. | 2–3 lines |
| **CTA** | One clear action: follow, DM keyword, save, or comment. | 1–2 lines |

**Total:** 150–200 words → ~1:00–1:20 min spoken at natural pace.

---

## Tone Rules (Non-Negotiable)

**NEVER use** (banned across all niches, all clients):
- `unlock`, `skyrocket`, `leverage`, `dive into`, `delve`, `it's important to note`
- `I'm excited to share`, `at the end of the day`, `in today's fast-paced world`
- `journey`, `space`, `landscape`, `ecosystem`, `paradigm`
- `game-changer`, `level up`, `next level`
- Passive voice, hedging, corporate fluff, filler sentences
- "Whether you're a beginner or a pro…", "Have you ever…?", "What if I told you…"

**ALWAYS use:**
- Short, punchy sentences. One idea per line.
- Speak directly to the viewer: "you / your" — never "people / they / everyone"
- Contractions: you're, I'll, that's, it's, don't, can't
- Line breaks for breathing room and scroll-stopping rhythm
- Energy that matches the hook — spicy hook = spicy script throughout
- Specific numbers, names, ages, timeframes wherever possible

**Tone target:** coaching call — direct, warm, zero BS, slightly provocative when the hook calls for it.

If client DNA loaded: client voice anchors take precedence over generic rules. Banned phrases stack on top of (do not replace) the universal banned list.

---

## Output Format

```
-------------------------------------------------
SCRIPT [N] — [First 5–6 words of hook]
-------------------------------------------------

HOOK
[Exact hook text — word for word, no changes]

BUILD UP
[2–4 lines. Agitate. Challenge. Create tension.]

VALUE
[The actual teaching. Numbered steps or clear points.]
[Specific. Not vague. Something worth screenshotting.]

PAY OFF
[1–3 lines. What changes for them now that they know this.]

CTA
[One action. Max 2 lines.]

EST. READ TIME: ~[X] sec
-------------------------------------------------
```

If 20 hooks were provided: write all 20 scripts in a row, separated by the divider line.

---

## Workflow

1. **Step 0 first** — check Client DNA, load if present.
2. **Read references/example-scripts.md** — calibration scripts in the right tone.
   - **If file missing:** output warning at top: `⚠️ example-scripts.md not loaded — calibrating from internal patterns. Quality may be below baseline.`
3. **Scan all hooks** — identify types (pain / results / curiosity / controversy / listicle / relatable / validation).
4. **Confirm niche + CTA** — if missing AND no DNA resolves them, ask once.
5. **Write in batches of 5** — after each batch, ask `Continue with the next 5?` UNLESS user requested all at once.
6. **Run tone checklist + Humanizer Pass** on every script before output.

---

## Hook Type → Build Up Strategy

| Hook Type | Signal Words | Build Up Approach |
|-----------|-------------|------------------|
| Pain | "If you're still...", "Why you can't..." | Validate → reframe cause → new perspective |
| Results | "$X in Y days", "My client..." | Acknowledge skepticism → context → method |
| Curiosity | "Nobody talks about...", "The real reason..." | Expand premise → make them question what they knew |
| Controversy | "Hot take:", "Stop doing X" | Stand firm → address objection → flip |
| Listicle | "3 things that...", "5 signs your..." | Quick stakes → straight to value |
| Relatable | "I almost quit.", "Three years ago I..." | Brief story → pivot to lesson |
| Validation | "You're not [X]. You're [Y]." | Specific example of the misdiagnosis → biological/structural truth |
| Insider standard | "If your [pro] hasn't asked you about X..." | Industry framing → why most miss it → what to look for |

---

## CTA Templates

- **Follow:** "Follow for one tactic like this every week — no fluff, just what works."
- **DM keyword:** "DM me [WORD] and I'll send you [lead magnet]."
- **Save:** "Save this. You'll want to come back to it when you're stuck."
- **Comment:** "Comment [WORD] below — I'll reply with [resource/answer]."
- **Link in bio:** "Link in bio — grab the free [resource] while it's up."

If client DNA loaded: use the CTA style preferences listed in DNA file (if any). Otherwise pick best fit for hook type.

---

## Niche Adaptation

The framework is universal. Vocabulary adapts to the niche:
- Coaching/consulting: clients, sessions, transformations, revenue milestones
- Finance/advisors: prospects, AUM, revenue per client, referrals
- Fitness: reps, habits, energy, consistency, body composition
- Real estate: leads, listings, closings, commissions
- Trades/HVAC: job tickets, seasonality, crew, upsells, margins
- Music/education: students, progress, dropout rates, parent conversations
- Menopause/women's health: estrogen, perimenopause, vasomotor symptoms, HRT, the gap (in care/research), midlife

---

## Final Step — Humanizer Pass

Run on EVERY script before output:

1. **AI buzzword scan** — check against full banned list. Rewrite any sentence containing them.
2. **Sentence length** — no sentence longer than 2 lines. Break or cut.
3. **Passive voice scan** — rewrite as active.
4. **Filler phrase scan** — `the truth is`, `let me tell you`, `here's the thing`, `the bottom line is` → cut.
5. **Niche specificity** — does the VALUE section have at least 2 niche-specific concrete details? If not, add.
6. **One-CTA rule** — only ONE action requested. No "follow AND save AND DM."
7. **Read-aloud test** — does the script land in 55–80 seconds at natural pace? Time it mentally.
8. **Banned-phrase scan (DNA)** — if client DNA loaded, scan for client-specific banned phrases. Rewrite.
9. **Tone match (DNA)** — read script against client's 3 winning posts. Does the rhythm/voice rhyme? If not, adjust.

---

## Tone Checklist (run before every output)

- [ ] Hook used word-for-word, zero edits
- [ ] No sentence longer than 2 lines
- [ ] Value section has at least 2 specific distinct points
- [ ] CTA has ONE action only
- [ ] Zero AI buzzwords (full banned list checked)
- [ ] Estimated read time is 55–80 seconds
- [ ] Reads like a coaching call, not a marketing brochure
- [ ] If DNA loaded: voice anchors echoed, banned phrases excluded
- [ ] Humanizer pass complete on every script

---

## Reference Files

- `references/example-scripts.md` — 3+ full calibration scripts (coaching, B2B finance, music school, and ideally one per niche-family). **Always read before writing the first batch.** If missing, warn user at top of output.
- `references/hook-types.md` — full hook taxonomy with build-up approach per type (optional but useful).
- `clients/[name].md` — Client DNA files (loaded by Step 0 when client name in trigger).

---

## Example Triggers

```
write scripts for these hooks
do scripts based on hooks above
make reels scripts for John, niche: financial advisor, CTA: DM "AUDIT"
напиши скрипти на ці хуки під клієнта Gabe
write 20 scripts for menopause coach, CTA: comment HORMONES
write scripts for these hooks, niche: HVAC, CTA: DM QUOTE
```

---

## Changelog v1 → v2

- Added Step 0 (Client DNA check) — voice anchors, banned phrases, lexicon, audience, winning/losing posts all loaded
- Added explicit fallback warning if `example-scripts.md` missing
- Expanded banned-words list (added: `journey`, `space`, `landscape`, `ecosystem`, `paradigm`, `game-changer`, `level up`, `next level`)
- Added 2 new hook-type → build-up strategies: Validation, Insider Standard
- Added niche-vocabulary entry for menopause/women's health
- Added Final Humanizer Pass with 9-step checklist
- Tone-match step now references client's 3 winning posts directly (was abstract before)
- EN/RU/UK trigger phrase variants
