---
name: content-pipeline
description: >
  End-to-end content production orchestrator. For each topic, fans out the full chain:
  viral-content-research (~20 viral posts) → hook-generator (exactly 20 hooks) → question-generator
  (5 voice-note questions for EACH of the 20 hooks) → reels-script-writer (1 full script
  for EACH of the 20 hooks) → caption-writer (1 caption + hashtags for EACH of the 20
  hooks). Every hook gets its own complete content package. Fully automatic — no
  checkpoints, no intermediate approvals, no "shall I continue?" prompts. Produces one
  Word (.docx) deliverable per topic containing all 20 hook packages.

  Trigger whenever the user says: "run content-pipeline", "content-pipeline for [topic]",
  "run the pipeline for [topic]", "full content pipeline [topic]", "batch content for
  [topic1, topic2, ...]", "запусти пайплайн", "повний контент по темі", "зроби повний
  контент", "the whole pipeline for [niche]", "all 20 packages for [topic]", or any request
  that clearly wants the entire content flow (research + 20 hooks + questions + scripts +
  captions) executed end-to-end for one or more topics. Use proactively whenever the user
  asks for "the whole thing" / "full content" / "повний контент" / "весь контент" from
  just a topic name.
version: 2.0
---

# Content Pipeline — Full Fan-Out Orchestrator (v2)

For each topic, produces **20 complete content packages** in a single `.docx` file. Each package = hook + 5 voice-note questions + full script + caption + hashtags. Fully automatic.

**Position in workflow:** invokes all 5 content skills end-to-end. This is the only skill that the team types one command and walks away from.

---

## The Shape (read this first)

```
TOPIC
 └─ 1 Research pass (~20 viral posts + patterns)
 └─ 20 Hooks (exactly — locked in v2 hook-generator)
     ├─ Hook 1 → 5 questions + 1 script + 1 caption+hashtags
     ├─ Hook 2 → 5 questions + 1 script + 1 caption+hashtags
     ├─ ...
     └─ Hook 20 → 5 questions + 1 script + 1 caption+hashtags
 └─ 1 final humanizer pass across all assembled outputs
 └─ 1 .docx file with all 20 packages inside
```

**No "pick top 3". No "pick best 1". No hook adapter step.** Every hook is treated equally — it gets its own full stack (questions + script + caption).

In batch mode (multiple topics), run the whole thing above for `topics[0]` → write its file → move to `topics[1]` → write its file, etc. Sequential, never parallel.

---

## Step 0 — Voice Calibration (Client DNA → Niche Profile → Universal)

**Runs before any pre-flight check.** Resolves voice context that gets passed into every underlying skill invocation in Steps 1–5.

Resolution priority — first match wins:

### Priority 1 — Client DNA
If `client_name` is provided OR a Client DNA block is pasted at the top of the conversation:
1. Look for `./clients/{client_name}.md` and read it in full.
2. If it exists, capture the entire DNA payload (identity, audience, voice anchors, banned phrases, lexicon, tone, CTA preferences, winning/losing posts, boundaries).
3. Pass it inline to every underlying skill invocation in Steps 1–5, prefixed with the line `Client DNA — {client_name}:` so each skill's own Step 0 recognizes it as inline DNA (in addition to file-based lookups).
4. **Set:** `voice_source = "client DNA — {client_name}"` and `voice_payload = <full DNA contents>`.

### Priority 2 — Niche Profile (fallback when no client DNA)
If no client DNA loaded (no client name OR client name given but file missing):
1. Derive niche slug from `topics[0]` or `niche` parameter:
   - "menopause coaching" → `menopause-coach`
   - "sales coach" → `sales-coach`
   - "HVAC" → `HVAC`
   - "financial advisor" → `financial-advisor`
   - "real estate agent" → `real-estate`
2. Look for `./niches/{niche-slug}.md` and read it in full.
3. If found, capture the niche profile contents and pass inline to every underlying skill invocation, prefixed with the line `Niche Profile — {niche-slug}:`.
4. **Set:** `voice_source = "niche profile — {niche-slug}"` and `voice_payload = <full niche profile contents>`.

### Priority 3 — Universal defaults
If neither file exists → underlying skills use their universal defaults.
- **Set:** `voice_source = "universal defaults"` and `voice_payload = null`.

### Operational rules
- **Never ask** "do you want me to use this file" — load silently.
- **Never block** if files missing — fall through priority chain.
- The `voice_source` flag is shown in the final report and in the .docx header.
- If client name was given but DNA file missing AND niche profile is loaded, this is fine — set both flags:
  - `dna_warning = "client name provided but no DNA file found at clients/{client_name}.md"`
  - `voice_source = "niche profile — {niche-slug}"`
  - Both flags appear in final report.

---

## Step 0.5 — Pre-flight Checks (NEW in v2)

**Run BEFORE Step 1.** A failure here halts the pipeline immediately with a clear message — better to fail in 5 seconds than mid-way through the 20-script generation.

Verify in this order:

1. **All 5 underlying skill files exist:**
   - `../viral-content-research/SKILL.md`
   - `../hook-generator/SKILL.md`
   - `../question-generator/SKILL.md`
   - `../reels-script-writer/SKILL.md`
   - `../caption-writer/SKILL.md`

2. **Critical reference files exist:**
   - `../hook-generator/references/hooks-database.md` — required for non-generic hooks
   - `../reels-script-writer/references/example-scripts.md` — required for tone calibration

3. **Python and python-docx available:**
   - Run `python3 -c "import docx"` — if it errors, the .docx writer cannot run.

4. **Output directory writable:**
   - Ensure `./output/` exists (create if missing).
   - Confirm write permission.

5. **Voice payload status (already resolved in Step 0):**
   - Client DNA loaded → continue (best calibration).
   - Client DNA missing but niche profile loaded → continue (good calibration).
   - Both missing → continue with universal defaults (acceptable, but lower quality).
   - If client name was provided but DNA file missing AND no niche profile, flag it: `dna_warning = "client name provided but no DNA file found at clients/{client_name}.md"` and `niche_warning = "no niche profile found at niches/{niche-slug}.md — output will use universal defaults"`. Continue.

**If any of checks 1–4 fail:** halt the pipeline. Output a single message:

```
❌ Pipeline pre-flight failed:
- [specific failure 1]
- [specific failure 2]

Fix the above before re-running. No files written.
```

If checks 1–2 pass with warnings only (e.g. references file is present but suspiciously short), note in final report but continue.

---

## Input Parameters

| Name | Type | Required | Default |
|---|---|---|---|
| `client_name` | string | no | none |
| `topics` | array of strings | yes | — |
| `language` | string | no | `en` |
| `platform` | string | no | `reels` |

Accepted `platform` values: `reels`, `shorts`, `tiktok`.
Accepted `language` values: `en`, `uk`, `ru` (any ISO-ish code works).

### Parsing natural-language invocations

Extract params from phrases like:
- `run content-pipeline for topic cold outreach` → `topics=["cold outreach"]`
- `pipeline for topics [cold outreach, objection handling, follow-up]` → `topics=["cold outreach","objection handling","follow-up"]`
- `content-pipeline for gabe-basketball, topic: dribbling drills` → `client_name="gabe-basketball"`, `topics=["dribbling drills"]`
- `full pipeline for sales-coach-mike — topics: enterprise sales, discovery calls — tiktok` → `client_name="sales-coach-mike"`, `topics=["enterprise sales","discovery calls"]`, `platform="tiktok"`
- `запусти повний пайплайн по темі холодний аутріч для клієнта mike` → `client_name="mike"`, `topics=["холодний аутріч"]`

**Never stop to ask** for missing optional params — fall through to defaults.

**For required params (`topics`):** if no topic can be parsed, ask once. Then stop. Do not invent a topic.

---

## Skill Locations (this workspace)

- viral-content-research → `../viral-content-research/SKILL.md`
- hook-generator → `../hook-generator/SKILL.md` (loads `../hook-generator/references/hooks-database.md`)
- question-generator → `../question-generator/SKILL.md`
- reels-script-writer → `../reels-script-writer/SKILL.md` (also reads `../reels-script-writer/references/example-scripts.md` and `../reels-script-writer/references/hook-types.md`). 5-part framework uses exact labels `HOOK / BUILD UP / VALUE / PAY OFF / CTA`.
- caption-writer → `../caption-writer/SKILL.md`
- Client DNA files → `../clients/{client_name}.md`
- Niche Profiles → `../niches/{niche-slug}.md` (NEW — fallback voice when no client DNA)

Paths are relative to this skill's directory (`./content-pipeline/`).

---

## Execution Flow — Fully Automatic

Run all steps below **without pausing between them**. Do not ask the user to approve intermediate outputs. Do not narrate "now moving to step 2". Stay silent until the final report.

### Step 1 — Viral Content Research (once per topic)

Invoke **viral-content-research**.

Inputs:
- `niche/topic` = current topic
- `platform` = pipeline platform
- `timeframe` = last 90 days (default)
- Voice payload (Client DNA OR Niche Profile, whichever resolved in Step 0)

Target output (per v2 of viral-content-research):
- Verified viral posts table (any video failing all-5-data-points rule is excluded — accept the lower count, do not pad)
- PATTERNS block
- TOP 3 CONTENT IDEAS block
- (If applicable) misinformation flags on harmful content

If the skill returns fewer than 20 posts that pass its strict inclusion rules, accept what it returns — do not pad, do not halt. The PATTERNS block is the critical downstream input; the full post table is secondary.

**Validation:** confirm the PATTERNS block is non-empty before moving to Step 2. If empty, retry the skill once with a slightly broader timeframe (`last 180 days`). If still empty, halt with: `❌ Topic "{topic}" returned no usable patterns. Niche may be too narrow or platform too restrictive.`

### Step 2 — Generate Exactly 20 Hooks (once per topic)

Invoke **hook-generator**.

Inputs:
- `topic/niche` = current topic
- `platform` = pipeline platform
- `research context` = PATTERNS + TOP 3 CONTENT IDEAS block from Step 1 so hooks ride what's actually working in the niche
- Voice payload (Client DNA OR Niche Profile, whichever resolved in Step 0)

**v2 hook-generator outputs exactly 20 hooks by default** — no override needed. Confirm output count in validation.

**Validation after Step 2:**
- Hook count = exactly 20. If skill returned 17 or 22, retry once with explicit instruction `Generate exactly 20 hooks. Not more, not fewer.`
- At least 7 distinct hook types across the 20 (per v2 hook-generator rule). If diversity check fails, accept anyway — don't loop.
- All 20 hooks fully filled in (no `[topic]` or `(niche)` placeholders). If any placeholder leaks through, retry that hook only.

Number the hooks 1–20 and keep their types attached — the final document is organized by hook number, so numbering must be stable.

### Step 3 — 5 Questions per Hook (20 × 5 = 100 questions per topic)

Invoke **question-generator** **for each hook** (20 separate invocations OR one invocation that processes all 20 — whichever matches the skill's contract).

Its native purpose is the voice-note question framework, so use it as-is (no repurposing / no adaptation overrides).

Inputs per hook:
- The exact hook text (verbatim)
- Topic + niche
- Voice payload (Client DNA OR Niche Profile, whichever resolved in Step 0)

Capture for each hook: 5 questions labeled Build-Up Q1, Build-Up Q2, Value Q3, Payoff Q4, CTA Q5.

**Validation after Step 3:**
- Each hook has exactly 5 questions
- Q1 and Q2 are in first person (audience voice)
- Q3, Q4, Q5 are in second person (directing the client)
- No question is identical across hooks (per v2 question-generator's "could this fit any hook?" rule)

If a single hook's questions fail validation, retry that hook only. If 3+ hooks fail in a row, halt and report: `❌ Question-generator returning generic output. Check question-generator/SKILL.md is loaded correctly.`

### Step 4 — Full Script per Hook (20 scripts per topic)

Invoke **reels-script-writer** **for each hook** (20 invocations).

⚠️ This skill halts and asks the user if niche or CTA is missing. **Pre-supply both every time**:

- `hook` = exact hook text (skill uses it word-for-word)
- `niche` = current topic framed as a niche
- `CTA` = one of the skill's five templates — picked per topic by priority:
  - Client DNA names a lead magnet → `DM keyword` (use that keyword + lead magnet)
  - Niche profile lists a default CTA preference → use that
  - Otherwise topic is tactical/educational → `Save`
  - Otherwise → `Follow`
  
  The same CTA choice applies across all 20 scripts for a given topic (consistency across the batch).
- `platform` = pipeline platform
- `research context` = relevant PATTERNS from Step 1
- Full voice payload (Client DNA or Niche Profile) if loaded

The skill's default "write in batches of 5, then ask to continue" behavior must NOT produce a chat-level checkpoint. Choose ONE of:
- Call the skill 20 times with one hook each (clean, no batch checkpoint), OR
- Instruct the skill up front: `Write all 20 scripts in one pass. Do not ask to continue between batches.`

Capture each script with the exact section labels `HOOK / BUILD UP / VALUE / PAY OFF / CTA` and its estimated read time.

**Validation after Step 4:**
- Every script has all 5 sections present and labeled correctly
- Every script's HOOK section is verbatim the original hook (zero edits)
- Estimated read time is between 55 and 80 seconds
- No banned words appear (per v2 reels-script-writer's expanded banned list)

If a single script fails validation, retry that script only. Failed scripts after 1 retry are kept with a flag in the final document.

### Step 5 — Caption + Hashtags per Hook (20 captions per topic)

Invoke **caption-writer** **for each hook** (20 invocations). One caption per script.

Inputs per hook:
- `script` = that hook's full script from Step 4
- `hook` = that hook's exact text
- Voice payload (Client DNA OR Niche Profile, whichever resolved in Step 0)
- Extra instruction each time:
  > *After the caption body, add a single line starting with `Hashtags:` followed by 10–15 platform-appropriate hashtags for the topic on the pipeline platform. Mix 2–3 broad (>1M posts), 4–6 mid (100K–1M), 3–5 niche (<100K). Vary hashtags across different hooks for the same topic so the 20 captions don't all look identical.*

The skill does not output hashtags natively; this extra instruction adds them.

Capture caption body + hashtags separately for each hook.

**Validation after Step 5:**
- Every caption is non-empty
- Every caption passes the v2 "verbatim-script check" (no sentence verbatim from script except hook)
- Every caption has exactly one CTA
- Every caption has 10–15 hashtags

If a caption mirrors the script structurally, retry that caption with: `Rewrite — this caption is too close to the script. Use a fresh angle.`

---

## Step 6 — Final Humanizer Pass (NEW in v2)

**After all 20 packages are assembled in memory but BEFORE writing the .docx**, run a final cross-package humanizer scan:

1. **Cross-hook repetition check:** scan all 20 hooks. If 4+ hooks share the same opener word (e.g. all start with "Why" or "If you're"), flag it. Acceptable only if 3 or fewer share an opener.

2. **Cross-script tone consistency:** spot-check 5 random scripts. If one reads dramatically different in tone from the others (e.g. one is academic while the rest are conversational), flag and re-run that one through reels-script-writer with `match the tone of the other 19 scripts in this batch` instruction.

3. **Cross-caption variety check:** scan all 20 captions. They should not all open the same way. If 4+ captions open with the same word/phrase, flag and rewrite the duplicates.

4. **Banned-word global sweep:** one final pass for `unlock`, `level up`, `game-changer`, `dive into`, `delve`, `leverage`, `skyrocket`, `journey`, `space`, `landscape`, `ecosystem`, `paradigm`, `it's important to note`, `at the end of the day`, `in today's fast-paced world`. If any survived, do a literal find-and-replace with niche-appropriate alternatives.

5. **Hashtag variety:** confirm hashtag pools across the 20 captions overlap by no more than 30% — if all 20 captions reuse the same 12 hashtags, force variety.

This pass is silent — log only what was changed, do not output to chat.

---

## Write the Deliverable

Ensure the output directory exists:

```
./output/
```

Write one **`.docx`** file per topic to:

```
./output/{YYYY-MM-DD}-{topic-slug}.docx
```

- `YYYY-MM-DD` = today's date
- `topic-slug` = lowercase topic, spaces → hyphens, strip punctuation, collapse repeats

**Filename collision handling (NEW in v2):** if a file with the same name already exists, append `-2`, `-3`, etc. before `.docx`:
- First run: `2026-05-01-cold-outreach.docx`
- Second run same day: `2026-05-01-cold-outreach-2.docx`

**Format: Microsoft Word (.docx), not markdown.** Build with `python-docx` (verified in pre-flight checks).

### Document structure

```
Heading 1: {Topic}
Paragraph: Date: {YYYY-MM-DD}
Paragraph: Platform: {platform} | Language: {language} | Client: {client_name or "—"} | Voice: {voice_source}

Heading 2: Research Insights
 - 5–8 bullets: key patterns, recurring hook types, themes, optimal length,
   top 3 content ideas. Pulled from Step 1's PATTERNS + TOP 3 CONTENT IDEAS
   blocks. Do NOT paste the full viral-posts table here — it's noise.
 - If Step 1 returned misinformation flags (v2): include them as a separate
   sub-list at the bottom of this section labeled "⚠️ Examples of what NOT to do:"

(Optional) Heading 2: Top Viral References
 - A compact list of 5 most relevant viral posts from Step 1: "@handle — Views — Hook"
 - Skip this section entirely if Step 1 returned <5 posts.

Heading 2: Hooks & Content Packages

For EACH hook i in 1..20, emit this block:

    Heading 2: Hook {i}
    Paragraph (italic, small): Type: {hook type}
    Paragraph (bold hook text)

    Heading 3: Voice-Note Questions
    Paragraph (bold): Build-Up · Q1
    Paragraph: {Q1 text}
    Paragraph (bold): Build-Up · Q2
    Paragraph: {Q2 text}
    Paragraph (bold): Value · Q3
    Paragraph: {Q3 text}
    Paragraph (bold): Payoff · Q4
    Paragraph: {Q4 text}
    Paragraph (bold): CTA · Q5
    Paragraph: {Q5 text}

    Heading 3: Script
    (For each of HOOK / BUILD UP / VALUE / PAY OFF / CTA:)
        Paragraph (bold): {SECTION LABEL}
        Paragraph(s): {section lines, one paragraph per line}
    Paragraph (italic): EST. READ TIME: ~{X} sec

    Heading 3: Caption
    Paragraph(s): {caption body, blank paragraph between logical chunks}
    Paragraph: (bold) Hashtags: (normal) {space-separated hashtags}

    Paragraph (separator): ────────────────────────────────────────
```

### Reference Python structure

```python
from docx import Document
from docx.shared import Pt
import os

# Filename collision handling
def get_unique_path(base_path):
    if not os.path.exists(base_path):
        return base_path
    name, ext = os.path.splitext(base_path)
    i = 2
    while os.path.exists(f"{name}-{i}{ext}"):
        i += 1
    return f"{name}-{i}{ext}"

doc = Document()
doc.styles['Normal'].font.name = 'Calibri'
doc.styles['Normal'].font.size = Pt(11)

doc.add_heading(topic, level=1)
doc.add_paragraph(f'Date: {date_iso}')
# voice_source is one of: "client DNA — name", "niche profile — slug", "universal defaults"
doc.add_paragraph(
    f'Platform: {platform} | Language: {language} | '
    f'Client: {client_name or "—"} | Voice: {voice_source}'
)

doc.add_heading('Research Insights', level=2)
for insight in insights:  # 5-8 bullets
    doc.add_paragraph(insight, style='List Bullet')

if misinformation_flags:  # NEW in v2
    doc.add_paragraph()
    p = doc.add_paragraph()
    p.add_run('⚠️ Examples of what NOT to do:').bold = True
    for flag in misinformation_flags:
        doc.add_paragraph(flag, style='List Bullet')

if top_viral_refs:
    doc.add_heading('Top Viral References', level=2)
    for ref in top_viral_refs:  # compact one-liners
        doc.add_paragraph(ref, style='List Bullet')

doc.add_heading('Hooks & Content Packages', level=2)

for i, pkg in enumerate(packages, 1):  # 20 packages
    doc.add_heading(f'Hook {i}', level=2)
    p = doc.add_paragraph()
    p.add_run(f'Type: {pkg["type"]}').italic = True
    p = doc.add_paragraph()
    p.add_run(pkg['hook']).bold = True

    doc.add_heading('Voice-Note Questions', level=3)
    for label, qtext in pkg['questions']:  # 5 (label, text) pairs
        p = doc.add_paragraph()
        p.add_run(label).bold = True
        doc.add_paragraph(qtext)

    doc.add_heading('Script', level=3)
    for section_label, lines in pkg['script_sections']:  # HOOK/BUILD UP/...
        p = doc.add_paragraph()
        p.add_run(section_label).bold = True
        for line in lines:
            doc.add_paragraph(line)
    p = doc.add_paragraph()
    p.add_run(f'EST. READ TIME: ~{pkg["read_time"]} sec').italic = True

    doc.add_heading('Caption', level=3)
    for para in pkg['caption_paragraphs']:
        doc.add_paragraph(para)
    p = doc.add_paragraph()
    p.add_run('Hashtags: ').bold = True
    p.add_run(' '.join(pkg['hashtags']))

    doc.add_paragraph('─' * 40)

output_path = get_unique_path(output_path)
doc.save(output_path)
```

---

## Batch Mode (Multiple Topics)

If `topics` has more than one entry:
- Run all 6 steps end-to-end for `topics[0]` → write its `.docx` → **then** move to `topics[1]`.
- Never parallelize. Never concatenate topics into one mega-file. One `.docx` per topic.
- **NEW in v2:** if a single topic fails mid-pipeline, log the failure, write whatever partial output is recoverable, and **continue with the next topic**. Do not halt the entire batch on one failure.
- At the end, report all files written (relative paths), the topic count, and any failures.

---

## Final Report to User

After all topics complete, output ONLY this — nothing else:

```
✅ Content pipeline complete.

Files written:
- ./output/{YYYY-MM-DD}-{topic-slug-1}.docx (20 packages)
- ./output/{YYYY-MM-DD}-{topic-slug-2}.docx (20 packages)
...

Voice: {voice_source}
Platform: {platform}

[If any topics failed, append:]
⚠️ Failed topics:
- {topic-slug-x}: {one-line reason}
```

If pre-flight checks failed, output instead:

```
❌ Pipeline pre-flight failed:
- [specific failure 1]
- [specific failure 2]

Fix the above before re-running. No files written.
```

Do NOT paste any hooks, scripts, captions, or research into chat. The document has everything. The user opens the file to read it — that's the point.

---

## Rules

- **No checkpoints mid-run.** Zero "shall I continue?" prompts, ever. Even between the 20 scripts or the 20 captions — the skills' batch-style checkpoints must not leak into the chat.
- **No condensation, no down-selection.** Every one of the 20 hooks gets its full stack (5 questions + script + caption+hashtags). Do not pick a favorite, do not shortlist, do not skip.
- **Question-generator is used as itself** (5 voice-note questions per hook). It is NOT a hook adapter in this pipeline.
- **Client DNA flows everywhere.** If it exists, every underlying skill must see it.
- **Respect each underlying skill's contract.** Re-read its SKILL.md file if unsure. v2 skills have specific Step 0 expectations — pass DNA correctly.
- **One `.docx` per topic.** Batch mode never merges.
- **English deliverables by default.** If `language` is not `en`, assemble in English first, then translate the final `.docx` at the end — do not translate intermediate skill outputs.
- **Chat stays quiet mid-run.** One final report at the end.
- **Pre-flight failures halt immediately.** Don't burn 10 minutes generating output that can't be written to disk.
- **Single-component failures retry once, then continue.** Don't let one bad caption kill 19 good packages.
- **Final humanizer pass before write.** Cross-package quality control is the orchestrator's job, not the underlying skills'.

---

## Why this shape

The user produces content at scale. One topic feeding into one "best hook → one script" flow leaves 19 viable hooks on the floor every run. The fan-out puts every hook through the full pipeline so nothing is wasted, and the `.docx` becomes the source of truth for a full content sprint per topic. Down-selection, if needed, happens in Word — not inside this skill.

The v2 changes (pre-flight, validation per step, final humanizer pass, error tolerance) are about making the orchestrator **trustworthy enough to leave running unattended** for 10–15 minutes. v1 worked but had silent failure modes that produced bad output without flagging. v2 either produces good output or tells you exactly what's broken.

---

## Example Triggers

```
run content-pipeline for topic cold outreach
content-pipeline for gabe-basketball, topic: dribbling drills
run the pipeline for topics [cold outreach, objection handling, follow-up cadence]
full content pipeline — client: sales-coach-mike, topic: enterprise sales
batch content for topics [topic1, topic2, topic3] — client: gabe-basketball
зроби повний контент по темах [холодний аутріч, закриття], клієнт: mike
повний пайплайн по темі веганські рецепти
запусти весь пайплайн для menopause coach, тема: hot flashes
the whole pipeline for John, topic: perimenopause weight gain
all 20 packages for topic: cold DM strategy
```

---

## Example Walkthrough

### Example A — with Client DNA

**User:** `run content-pipeline for menopause coach for John, topic: perimenopause weight gain`

**Orchestrator:**
1. Parse → `topics=["perimenopause weight gain"]`, `client_name="John"`, `language="en"`, `platform="reels"`
2. **Step 0:** Look for `clients/John.md` → found → load DNA payload (voice anchors, banned phrases, audience, lexicon, winning posts). `voice_source = "client DNA — John"`
3. **Step 0.5 (pre-flight):**
   - All 6 SKILL.md files present ✓
   - `hooks-database.md` present, 314 templates ✓
   - `example-scripts.md` present ✓
   - `python3 -c "import docx"` returns OK ✓
   - `./output/` writable ✓
4. **Step 1:** viral-content-research with voice payload → verified posts + PATTERNS + TOP 3 IDEAS
5. **Step 2:** hook-generator with research context + voice payload → exactly 20 hooks
6. **Step 3:** question-generator per hook (×20) with voice payload → 100 questions
7. **Step 4:** reels-script-writer per hook (×20), CTA="DM keyword" (DNA names a lead magnet) → 20 scripts
8. **Step 5:** caption-writer per hook (×20) with hashtag instruction → 20 captions+hashtags
9. **Step 6 (final humanizer):** cross-package quality control
10. Build `./output/2026-05-01-perimenopause-weight-gain.docx`
11. Report:

```
✅ Content pipeline complete.

Files written:
- ./output/2026-05-01-perimenopause-weight-gain.docx (20 packages)

Voice: client DNA — John
Platform: reels
```

### Example B — no DNA, niche profile fallback (NEW in v2.1)

**User:** `run content-pipeline for menopause coach, topic: hot flashes`

**Orchestrator:**
1. Parse → `topics=["hot flashes"]`, `client_name=None`, niche derived from topic = `menopause-coach`
2. **Step 0:** No client_name → skip Priority 1. Look for `niches/menopause-coach.md` → found → load niche profile. `voice_source = "niche profile — menopause-coach"`
3. **Step 0.5 (pre-flight):** all checks pass ✓
4. **Steps 1–5:** all underlying skills receive the niche profile as voice payload (audience inner monologue, voice anchors, banned phrases, lexicon, winning hook patterns from real menopause-coach creators)
5. **Step 6:** humanizer pass
6. Build `./output/2026-05-01-hot-flashes.docx`
7. Report:

```
✅ Content pipeline complete.

Files written:
- ./output/2026-05-01-hot-flashes.docx (20 packages)

Voice: niche profile — menopause-coach
Platform: reels
```

The output quality is materially better than v1's no-DNA mode — the niche profile carries 80% of what a client DNA would carry, just at the niche level.

### Example C — neither DNA nor niche profile

**User:** `run content-pipeline for topic: artisan candle making`

**Orchestrator:**
1. Parse → no client, no matching niche profile (`niches/artisan-candle-making.md` doesn't exist)
2. **Step 0:** Both Priority 1 and Priority 2 fail → `voice_source = "universal defaults"`
3. **Step 0.5:** Pre-flight passes ✓ — universal defaults is valid, just less calibrated.
4. **Steps 1–5:** underlying skills use their own universal craft rules.
5. Report:

```
✅ Content pipeline complete.

Files written:
- ./output/2026-05-01-artisan-candle-making.docx (20 packages)

Voice: universal defaults
Platform: reels

ℹ️ For better quality, consider creating a niche profile at niches/artisan-candle-making.md
```

---

## Changelog v1 → v2

- **NEW: Step 0** — formalized Client DNA loading with explicit DNA payload format passed inline to underlying skills
- **NEW: Step 0.5** — pre-flight checks (file existence, python-docx availability, output dir writable). Halt early instead of mid-pipeline.
- **NEW: Step 6** — final cross-package humanizer pass before writing .docx. Catches what individual skills miss.
- **NEW: per-step validation** — verify hook count, question count, script structure, caption verbatim-checks. Single-component failures retry once.
- **NEW: filename collision handling** — `-2`, `-3` suffix when same-day reruns happen.
- **NEW: misinformation flags propagation** — if v2 viral-research flags harmful content, it appears in the .docx as "Examples of what NOT to do" block.
- **NEW: batch error tolerance** — failed topic in a batch doesn't kill remaining topics.
- **Updated: trigger phrases** — added EN/RU/UK variants and natural-language aliases (`the whole pipeline`, `all 20 packages`, `повний контент`, `запусти пайплайн`, `весь пайплайн`).
- **Updated: example walkthrough** — now reflects v2 underlying skills (DNA loaded indicator, validation passes, etc.).
- **Updated: final report format** — includes DNA status and per-file package count.
- **Unchanged: fan-out architecture, output structure, .docx schema, sequential batch mode** — these were already strong in v1 and don't need to change.
