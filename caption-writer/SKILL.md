---
name: caption-writer
description: >
  Use this skill whenever the user wants to write Instagram or TikTok captions for short-form video scripts.
  Trigger on any mention of: "write caption for this script", "caption for [client/topic]",
  "write the caption", "напиши капшин", "капшин до цього скрипту", "напиши описание под видео",
  "create caption based on script", "caption for reel", "Instagram caption", "TikTok caption",
  "write captions for all scripts". This skill takes a finished script + hook → writes a caption
  that acts as a mini-trailer for the video. The caption does NOT repeat the script word-for-word
  — it teases the topic, hooks attention, and pushes the viewer to watch the video or take action.
version: 2.0
---

# Skill: Caption Writer (v2)

Takes a finished script + hook → writes an Instagram/TikTok caption that acts as a mini-trailer for the video. The caption does NOT repeat the script word-for-word — it teases the topic, hooks attention, and pushes the viewer to watch or take action.

**Position in workflow:**
```
Viral Research → Hook Generator → Question Generator → Script → Caption Writer ← YOU ARE HERE
```

---

## Step 0 — Voice Calibration (Client DNA → Niche Profile → Universal)

**This step runs FIRST.**

Resolve voice context in priority order. The first one that resolves is the only one used.

### Priority 1 — Client DNA
If a client name is provided ("caption for John's script", "капшин для Gabe", "captions for sales-coach-mike scripts") OR a Client DNA block is at the top of the conversation:
- Look for `clients/[client-name].md` and read it in full.
- If found:
  - **Voice anchors** become the tone target — caption hook line and body must echo their rhythm.
  - **Banned phrases** — hard exclude.
  - **Lexicon** — weave naturally into body.
  - **Audience description** — caption speaks directly to this audience, not a generic "you."
- **Set:** `voice_source = "client DNA — [name]"`

### Priority 2 — Niche Profile (fallback when no client DNA)
If no client DNA was loaded:
- Derive niche slug from the script's topic/niche.
- Look for `niches/[niche-slug].md` and read it in full.
- If found:
  - **Voice anchors** from the niche profile shape caption tone.
  - **Banned phrases** are hard-excluded.
  - **Lexicon** weaves into body.
  - **Audience inner monologue** makes the caption land for the actual reader, not a generic "viewer."
- **Set:** `voice_source = "niche profile — [niche]"`

### Priority 3 — Universal defaults
If neither file exists → use generic coaching-call tone and the universal banned-words list.
- **Set:** `voice_source = "universal defaults"`

### Operational rules
- **Never ask** "do you want me to use this file" — load silently.
- **Never block** on missing files.
- In INTERNAL CHECK block at end of caption, add line:
  - `Voice: client DNA — [name]`
  - `Voice: niche profile — [niche]`
  - `Voice: universal defaults`

---

## Trigger Phrases

EN: `write caption for this script` · `caption for [client/topic]` · `write the caption` · `create caption based on script` · `caption for reel` · `Instagram caption` · `TikTok caption` · `write captions for all scripts`

RU: `напиши капшин` · `напиши описание под видео` · `капшн под этот скрипт`

UK: `напиши капшин` · `капшин до цього скрипту` · `описання до цього відео` · `капшн під цей скрипт`

---

## Input

- **Required:** Script (the full text the client recorded/will say on camera) — auto-read from previous output if available.
- **Required:** Hook (the opening line) — already written, embedded in the script.
- **Optional:** CTA type — lead magnet keyword ("comment X to get Y") OR follow CTA ("follow for more"). Default: follow CTA.
- **Optional:** Client niche and name (triggers Step 0 DNA lookup).

If multiple scripts are in the conversation: write a caption for each. Do not ask the user to confirm "for which script" — write for all in order.

---

## Core Rules — Read These First

### ✅ Caption is NOT the script
The caption must NOT repeat the script sentence by sentence. It covers similar themes and nudges the viewer toward watching — like a trailer, not a transcript.

**Test:** if any sentence in the caption appears verbatim in the script (or with only 1–2 word changes), the caption fails. Rewrite.

**Specifically:**
- The caption can use the same HOOK as the first line (this is OK — it's the calling card).
- After the hook, every sentence must be either (a) a NEW phrasing of the script's idea, or (b) a fresh angle/scenario the script doesn't cover.
- Do NOT mirror the script's structure (HOOK → BUILD UP → VALUE → PAY OFF → CTA). Caption has its own structure.

### ✅ No fluff
Remove all vague, unquantifiable language. These words are banned:
- "real work", "real effort", "serious work"
- "next level", "get better", "level up"
- "amazing", "incredible", "game-changer", "transformation" (used vaguely)
- "do you really put the work in?"
- Any phrase that could apply to any topic in any niche

Every sentence must be **specific and concrete**. If you can't picture what it means → rewrite it.

**Fluff example:** "Your kid needs to put in real work to see results."
**Fixed:** "Your kid gets 3 hours of court time per week. That's what you're working with."

### ✅ No ChatGPT language
The caption must sound like a real human wrote it — direct, conversational. Avoid:
- "In today's world..."
- "It's no secret that..."
- "Whether you're a beginner or a pro..."
- "Have you ever wondered…"
- Question marks used as filler ("Want to get results?")
- Passive constructions ("It has been shown that...")
- "Let me share with you..."

### ✅ Direct tone — Chris Williamson / coaching call style
Short, punchy sentences. No filler. Sounds like the client is talking directly to ONE person. Authentic, not polished.

### ✅ Check cohesiveness before finalizing
Read the caption out loud. Each sentence must flow logically into the next. If a sentence feels disconnected — rewrite or remove it.

### ✅ Client DNA wins (if loaded)
Voice anchors and banned phrases from the client's DNA file override generic rules above. If the client says "girlies" in voice anchors and the universal rules say "speak directly," go with "girlies" because it's the client's voice.

---

## Caption Structure

```
[HOOK]
One sentence that grabs attention immediately.
Same hook as the video — or a tight variation. Never bland.

[BODY]
2–4 sentences max.
Tease the main point of the video without giving everything away.
Be specific. Use real numbers, real situations, real language from the niche.
Do not summarize the script — create curiosity about it.

[CTA]
Option A (lead magnet): "Comment [WORD] and I'll send you [specific thing]."
Option B (follow): "Follow for more on [specific topic]."
One CTA only. Never both.
```

---

## Output Format

All output in English regardless of input language.

```
CAPTION — [CLIENT / TOPIC] / Script #[N]

[Full caption text — hook + body + CTA]

━━━━━━━━━━━━━━━━━━━━━━━━━━━━
INTERNAL CHECK:
✅ Does not repeat the script word-for-word
✅ No fluff words
✅ No ChatGPT language
✅ Reads cohesively out loud
✅ One clear CTA at the end
✅ Specific (numbers / names / scenarios)
✅ DNA-aligned (if loaded)
```

If multiple scripts in input → output multiple captions, separated clearly.

---

## Quality Control — Before Finalizing

- [ ] Caption does not mirror the script sentence by sentence (only the hook may match)
- [ ] Hook is strong — first line stops the scroll
- [ ] Body teases without revealing everything
- [ ] Zero fluff words — every phrase is specific and concrete
- [ ] Sounds like a human, not an AI
- [ ] Sentences flow logically — passes the "read aloud" test
- [ ] Exactly one CTA at the end
- [ ] Length: 3–6 sentences total (not counting the CTA)
- [ ] If DNA loaded: voice anchors echoed, banned phrases excluded
- [ ] Humanizer pass complete

---

## Final Step — Humanizer Pass

Run on EVERY caption before output:

1. **Verbatim-script check** — scan caption sentence by sentence against the script. If any sentence is a verbatim or near-verbatim copy → rewrite from a different angle.
2. **AI buzzword scan** — check full banned list. Rewrite.
3. **Specificity check** — at least 1 specific number, name, or concrete scenario in the body. If purely abstract, add one.
4. **Generic test** — could this caption work for any topic in any niche? If yes, sharpen.
5. **Filler phrase scan** — `here's the thing`, `the truth is`, `let me share`, `imagine if`, `picture this` → cut or replace.
6. **CTA check** — exactly ONE action requested. If multiple, pick one and cut others.
7. **Sentence rhythm** — alternate short and slightly longer sentences. Read aloud. If it feels monotonous, vary.
8. **Banned-phrase scan (DNA)** — if client DNA loaded, scan for client-specific banned phrases. Rewrite.
9. **Voice-anchor echo (DNA)** — does at least one sentence rhyme with a voice anchor from DNA? If not, adjust without forcing.

---

## Example

**Input:**
- Script topic: Kids basketball — parents overestimate how much their child practices
- Hook: "Your kid doesn't practice as much as you think."
- CTA type: Lead magnet — comment "PLAN" to get training schedule
- Client DNA: Gabe Basketball — voice anchors include "let's be honest", "the work", "actual reps"

**Output:**
```
Your kid doesn't practice as much as you think.

Most parents tell me their kid is working hard every day. Then I show them the numbers. Two team practices a week. Maybe a game. That's 3 hours of court time — not exactly daily grinding.

Let's be honest: the gap between where your kid is and where you think they are is where development gets lost.

Comment PLAN and I'll send you the exact weekly training schedule I give my athletes.
```

---

## What NOT to Do

- ❌ Do not summarize the script. The caption is a trailer, not a transcript.
- ❌ Do not include hashtags unless explicitly requested.
- ❌ Do not include emoji unless the client's voice anchors include emoji.
- ❌ Do not write 2 CTAs ("follow AND DM").
- ❌ Do not start every caption the same way (vary openers across a batch).
- ❌ Do not invent facts not in the script.

---

## Example Triggers

```
write caption for this script
caption — sales coaching / topic: cold outreach
напиши капшин до скрипту
write captions for all scripts above
caption for Gabe basketball script
caption for John's perimenopause script, CTA: comment HORMONES
напиши капшн під цей скрипт для клієнта Gabe
```

---

## Changelog v1 → v2

- Added Step 0 (Client DNA check) — voice anchors, banned phrases, lexicon, audience all loaded
- Strengthened "caption is NOT the script" rule with explicit verbatim-check in humanizer pass
- Added explicit "do not mirror script structure" rule
- Expanded banned-words list (added: `transformation`, `let me share`, `imagine if`, `picture this`)
- Added "voice-anchor echo" check in humanizer pass when DNA loaded
- Added EN/RU/UK trigger phrase variants
- Multiple scripts in input → multiple captions in output (no need to ask which)
