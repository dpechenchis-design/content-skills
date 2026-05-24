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

## How to install (use on every device)

This repo is packaged as a **Claude Code plugin marketplace** (`.claude-plugin/`), so
you install it once per device with two commands and keep every device in sync from git.
All six skills ship in a single plugin named `content-skills`.

On each device, inside Claude Code:

```
/plugin marketplace add dpechenchis-design/content-skills
/plugin install content-skills@content-skills
```

This marketplace ships **two plugins**. The second, `bulletproof`, is the imported
Bulletproof Skill Pack (33 coaching/marketing skills) plus the standalone Propaganda
Machine. Install it too if you want those:

```
/plugin install bulletproof@content-skills
```

> Note on `bulletproof`: several of its skills were built for an external agent
> platform (Circle, ClickUp, ActiveCampaign, Slack) and are reference-only in Claude
> Code. The original bundle's daily remote auto-updater (`skill_pack_updater`) was
> **deliberately left out** — it would let an outside endpoint overwrite your skills
> daily without review. Use `/plugin marketplace update content-skills` to pull
> vetted updates from this repo instead.

> While these changes live on a feature branch (not `main`), pin the branch when adding:
> `/plugin marketplace add dpechenchis-design/content-skills@claude/fervent-maxwell-XswRg`
> Once merged to `main`, the plain `owner/repo` form above works.

After installing, the skills are invocable as `content-skills:hook-generator`,
`content-skills:content-pipeline`, etc. (Claude also triggers them automatically from
the natural-language phrases listed in each `SKILL.md`).

**To pull updates** after you push changes to this repo, run on each device:

```
/plugin marketplace update content-skills
```

Because the plugin sets no pinned `version`, every new commit is treated as a new
version, so `update` always fetches your latest edits.

The plugin bundles `clients/`, `niches/`, and the per-skill `references/` files, so
voice calibration works out of the box. Build your own profiles with
`niches/_TEMPLATE.md` and `clients/_TEMPLATE.md`.

### Alternative: manual install (single device)

Drop this folder into `~/.claude/skills/` directly. See
`CHANGELOG.md → "Migration checklist (v2.1 deployment)"` for the step-by-step. This
does **not** sync across devices — prefer the marketplace method above.
