# Content Skills v2.1 — Folder Map

> Quick reference for what each folder/file does. Read CHANGELOG.md for the full upgrade story.

---

## What's inside

```
skills-v2/
│
├── README.md                      ← you are here
├── CHANGELOG.md                   ← full v2.1 upgrade explanation + migration steps
│
├── viral-content-research/        ← Skill 1 — finds viral videos in any niche
│   └── SKILL.md
│
├── hook-generator/                ← Skill 2 — writes 20 video hooks for any niche
│   └── SKILL.md
│   (also needs: references/hooks-database.md — 314 templates, NOT in this zip)
│
├── question-generator/            ← Skill 3 — generates 5 voice-note questions per hook
│   └── SKILL.md                     so client can record raw material for scripts
│
├── reels-script-writer/           ← Skill 4 — writes full Reel/TikTok scripts from hooks
│   └── SKILL.md                     5-part structure: HOOK / BUILD UP / VALUE / PAY OFF / CTA
│   (also needs: references/example-scripts.md — calibration scripts, NOT in this zip)
│
├── caption-writer/                ← Skill 5 — writes captions based on scripts
│   └── SKILL.md                     does NOT mirror script — writes a "trailer" instead
│
├── content-pipeline/              ← Skill 6 — orchestrator (runs all 5 above automatically)
│   └── SKILL.md                     produces one .docx with 20 complete content packages
│
├── clients/                       ← per-client voice files (you build these)
│   └── _TEMPLATE.md                 use this template to build clients/[name].md
│                                    files. 30–60 min per top-tier client.
│
└── niches/                        ← per-niche voice files (NEW in v2.1)
    ├── _TEMPLATE.md                 use this template to build niches/[niche].md
    ├── menopause-coach.md           ← built example #1 — fully calibrated
    └── sales-coach.md               ← built example #2 — fully calibrated
```

---

## Workflow at a glance

```
TOPIC (e.g. "perimenopause weight gain")
    ↓
viral-content-research → finds ~20 viral videos + patterns
    ↓
hook-generator → writes 20 hooks based on those patterns
    ↓
question-generator → 5 questions per hook (100 questions total)
    ↓                  → client records voice notes answering them
reels-script-writer → 1 full script per hook (20 scripts)
    ↓
caption-writer → 1 caption per script (20 captions)
    ↓
.docx file with all 20 content packages
```

`content-pipeline/SKILL.md` runs all 5 above automatically with one command.

---

## How voice calibration works (v2.1)

When any skill runs, Step 0 looks for voice context in this order:

1. **Client DNA** — `clients/[client-name].md` — best, most specific
2. **Niche Profile** — `niches/[niche-slug].md` — fallback, very good (NEW)
3. **Universal defaults** — built into each SKILL.md — base level

The first one that resolves wins. Build niche profiles for your top niches — they cover the gap when individual clients don't have DNA files.

---

## What's NOT in this zip (you need to keep these)

Two reference files live in your existing repo but were not part of this update — keep them where they are:

- `hook-generator/references/hooks-database.md` — 314 hook templates
- `reels-script-writer/references/example-scripts.md` — calibration scripts

If you don't have these yet, the skills will still run but show a warning at the top of output: *"⚠️ [filename] not loaded — quality may be below baseline."*

---

## How to deploy

See `CHANGELOG.md → "Migration checklist (v2.1 deployment)"` for the step-by-step. Short version:

1. Drop this entire folder into your skills directory (or upload the contents to your GitHub repo).
2. Make sure `references/` files (above) are still in place.
3. Build niche profiles for your top niches using `niches/_TEMPLATE.md`.
4. Optionally build client DNA files using `clients/_TEMPLATE.md`.
5. Test: `run content-pipeline for topic [niche]` — should show `Voice: niche profile — [niche]` in final report.
