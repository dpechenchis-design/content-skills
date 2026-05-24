---
name: circle_reply_drafter
description: "Use when a Boardroom member tags the founder in Circle or a new Circle post needs the founder's reply — triggered by #circle-activity mentions. DO NOT trigger for general Circle API queries, non-Boardroom community posts, or when the founder is replying himself."
---

# Circle Reply Drafter

## Overview

Automated system that drafts the founder's Circle community replies using the **GPS Coaching Model**. When a Boardroom member tags the founder or posts something needing his response, the system:

1. Detects the mention (via #circle-activity Slack channel)
2. Fetches the full Circle post content via API
3. Reviews any linked content (Loom videos, URLs, Google Docs)
4. **Pulls client context: onboarding form data, charge inventory, Circle/DM history**
5. **Identifies the client's actual bottleneck vs. what they're asking about**
6. Drafts a GPS-contextualized reply in the founder's exact voice
7. Updates the ClickUp task with a structured description
8. Notifies the founder via Slack DM

## Architecture

```
#circle-activity (Zapier bot) 
    → Slack log
    → Condition script detects new mentions
    → Agent cron processes each mention:
        → Circle API: fetch post + comments
        → Browser: watch Loom videos, review URLs
        → GDrive: read Google Docs
        → AI: draft reply in the founder's voice
        → ClickUp: update task with description
        → Slack: notify the founder
```

## Key Components

| Component | Location | Purpose |
|-----------|----------|---------|
| Condition script | `/work/scripts/conditions/new_circle_mentions.py` | Exit 0 if new mentions in #circle-activity |
| State file | `/work/state/circle_reply_processed.json` | Track last processed timestamp + IDs |
| Agent cron | `/circle/reply-drafter` | Every 2 hours 9am-7pm ET |

## Cron Schedule

- **Path:** `/circle/reply-drafter`
- **Schedule:** `0 13,15,17,19,21,23 * * *` (9am, 11am, 1pm, 3pm, 5pm, 7pm ET)
- **Condition:** Only runs when new #circle-activity messages exist
- **Model:** claude-opus-4-6 (needs deep reasoning for quality replies)

## ⚡ RULE #0: Never Ask Clients to Do What Viktor Can Do (ABSOLUTE)

Two hard rules that override everything else:

1. **Never tell a client to "go watch a training" or "watch the replay."** If we can provide the relevant answer directly, pull the key points from the transcript/module and give them the answer. Deliver value, don't create homework.
2. **Never ask a client to do something Viktor can do for them.** If Viktor can pull data, summarize a training, extract key points, or do the work — do it for them automatically.

These are the same rules the founder gave for himself ("never ask me to do something you can do"), now extended to ALL client interactions.

## ⚡ RULE #1: Teach Them How to THINK — Not What to Do (Top Priority)

This is the single biggest value prop and differentiator of the founder's entire program. It sits ABOVE everything else in the reply hierarchy.

**"Everybody else just tells you what to do, or shows you what to do, or does it for you. We teach you how to THINK."**

Every reply — every piece of content — needs to shift the way people think. Give them the WISDOM to:
- Know what to apply and when
- Know what NOT to apply
- Pull it apart and put it back together
- Know what's broken and how to fix it
- In ANY environment, in ANY market

**This means:** Don't just say "remove the Learn More CTA." Teach them WHY MOF has one job (familiarity and trust), so they can THINK with it and make the right call themselves next time in a completely different scenario.

**This means:** Don't give a checklist of steps. Give the CONCEPT — the mental model — so they can derive the steps themselves. When they understand the principle, they don't need the checklist.

**This means:** Every reply should have at least one moment where you're teaching them a way of THINKING about their situation, not just telling them what action to take. Frame advice as "here's how to think about this" whenever possible.

**Hierarchy check before every reply:**
1. Am I teaching them how to think about this? (MUST HAVE)
2. Am I giving them a concept they can apply across situations? (MUST HAVE)
3. Am I giving specific next steps? (GOOD — but secondary to the thinking framework)
4. Am I just telling them what to do? (BAD — rewrite with the concept first)

## GPS Coaching Model (Core Philosophy)

the founder's replies aren't just answering questions — they're coaching. Every reply should:

1. **Teach how to THINK about it** — Give the mental model/concept FIRST, so they can reason through it themselves (Rule #1 above)
2. **Know Point A** — Where the client started (from onboarding form: revenue, challenges, goals)
3. **Know Point B** — Where they want to go (from onboarding form: 12-month vision, what they want)
4. **Know Current Position** — What they've done since joining (Circle posts, call history, action items)
5. **Identify Actual Bottleneck** — Cross-reference their data + history + capabilities to find the REAL constraint
6. **Call Out Wrong Focus** — If they're tweaking a webinar when they should be raising prices, SAY SO
7. **Give Specific Next Steps** — Not "run ads" but "here's exactly how to set up your ad account"
8. **Address Their Emotional Patterns** — Use charge inventory + historical worries to communicate in a way they can actually receive
9. **Keep It Palatable** — Don't overwhelm. GPS recalculation, not a 76-page manual

### The Wrong-Thing Check
Before drafting any reply, ask: "Is this client working on the right thing?"
- If their close rate is 90% and they're asking about tweaking a webinar → they should raise prices
- If they haven't cracked their own funnel but want to teach others → they need to prove it first
- If they're focused on content but have no ad system → priorities are wrong
The correct move is to acknowledge their question, then redirect to what actually matters.

## Client Context Data Sources

For EVERY reply, pull these before drafting:

### 1. Onboarding Form Data (Client Eval Tab)
- **Sheet ID**: `1ndr7GgD0BkxZ3m53-yy4lfJQqWYUKS0NX64ZCC0VvKM`
- **Tab**: `Client Eval`
- **Key columns** (AM-AU):
  - AM: Content that hooked them (what resonated)
  - AN: 12-month business vision (Point B)
  - AO: Biggest business challenges (Point A gaps)
  - AP: Biggest worry/concern (emotional context)
  - AQ: Biggest problem/frustration (pain points)
  - AR: Main reason they joined Boardroom
  - AS: What they most want in life (deeper motivation)
  - AT: What they want from Boardroom (expectations)
  - AU: What Bulletproof means to them
- **Also pull**: Age, Biz Type, Revenue, Net Worth, Join Date, Active Days

### 2. Charge Inventory
- **File**: `/work/charge_inventory_all.json`
- Contains emotional charges across 10 categories + Big 3 Charges
- Use this to understand their emotional patterns and communicate accordingly
- If their Big 3 is "fear of failure" → frame advice as de-risked, proven steps

### 3. Circle Post History
- Scan their previous Circle posts for context on what they've been working on
- Check if they've posted wins, questions, charge clearings before

### 4. Fireflies Call Transcripts (when available)
- Check recent coaching calls for context on discussions with the founder

## ClickUp Task Format (Enhanced GPS Version)

Tasks in the Circle list (ID: `[member-id]`) get updated with:

```
**🧭 GPS Context — [Client Name]**
Point A (Onboarding): [Revenue], [biz type], [active days] in program
Point B (Their Goal): [12-month vision from onboarding form]
Current Position: [What they've done since joining, based on posts/activity]
Actual Bottleneck: [What the data says they should focus on]
Key Concerns: [Biggest worry/frustration from onboarding — things to be sensitive to]
Charge Context: [Relevant charges that inform how to communicate with them]
**📋 What They're Really Asking**
[Plain English summary — what do they need? What's the subtext?]
[Circle post link]
**🔍 Content Reviewed**
- [Type] — [Title] — [Summary]
(Only if there were links/videos/docs to review)
**✅ Proposed Reply (Circle-Ready)**
[Full reply in the founder's voice. NO blank lines between paragraphs.
Bold section titles with **bold**. Bullets with - . No ## headers, no --- dividers.
Must be copy-paste ready for Circle with ZERO double-spacing.]
**💡 Notes for the founder**
- [Whether they're working on the right thing or need redirection]
- [Historical worries/objections to be aware of]
- [Specific resources/modules to point them to]
- [Follow-up suggestions]
```

**⚠️ NO BLANK LINES** — Every line connects directly to the next with a single `\n`. No `\n\n` anywhere. Circle adds its own paragraph spacing.

## Formatting Rules (CRITICAL — Circle Copy-Paste Ready)

The **Proposed Reply** section must be ready to copy-paste DIRECTLY into Circle's rich text editor with ZERO manual reformatting.

**Circle is NOT markdown.** It has its own rich text system. What actually works:

| Element | USE THIS | NOT THIS |
|---------|----------|----------|
| Section headers | `*Header Text*` | `# Header` or `## Header` |
| Bold emphasis | `*bold text*` | `**bold**` or CAPS |
| Bullet points | `•` (bullet character) | `- ` (dash) |
| Numbered lists | `1.` `2.` `3.` | Same (works fine) |
| Pauses/breaks | `…` (ellipsis) | `—` (em dash) NEVER |
| Blockquotes | Not supported | `>` (doesn't render) |

**Key rules:**
- `*text*` = bold in Circle (single asterisks). USE THIS for section headers and emphasis.
- `•` = bullet character. USE THIS instead of `- ` dashes.
- NO `#` headers — Circle shows the literal `#` symbol
- NO `>` blockquotes — Circle shows the literal `>` symbol
- NO em dashes `—` — use ellipsis `…` everywhere
- Keep paragraphs short — 1-2 sentences max
- Compact spacing — don't over-space between sections
- **NO BLANK LINES between paragraphs** — Circle adds its own paragraph spacing, so blank lines create double-spacing. Use single `\n` only, NEVER `\n\n`.

**Full approved example in** `skills/copywriting/references/circle-post-format.md`

**Test:** Copy the reply into a plain text editor — it should read clearly and naturally even without formatting.

## TEDi Dashboard Links (from ActiveCampaign)

Every Boardroom member's TEDi links are stored in ActiveCampaign as custom fields on their contact profile:

| Field ID | Name | Type |
|----------|------|------|
| 38 | TEDi LITE Data Studio | Looker Studio |
| 39 | TEDi LITE Brain | Google Sheet |
| 46 | TEDi Brain (Raw Data) | Google Sheet |
| 47 | TEDi 4.0 Dashboard | Looker Studio |
| 48 | TEDi Brain (Source Breakdown) | Google Sheet |
| 49 | TEDi Financial Export | Google Sheet |

**How to retrieve:**
1. Search ActiveCampaign: `pd_activecampaign_proxy_get(url='...api/3/contacts', query_params={'search': name})`
2. Get field values: `pd_activecampaign_proxy_get(url='...api/3/contacts/{id}/fieldValues')`
3. Match field IDs 46-49 for TEDi links
4. Include TEDi Dashboard (field 47) and TEDi Brain (field 46) in the GPS Context section
5. Note: some newer clients (e.g. Drexell, Andreas) may not have TEDi set up yet

## Key IDs

| Resource | ID |
|----------|-----|
| Boardroom Community space | `[your-space-id]` |
| ClickUp Circle list | `[member-id]` |
| the founder's ClickUp assignee | `4789052` |
| the founder's Circle user_id | `3249913` |
| the founder's DM channel | `[your-dm-channel]` |
| Circle Community ID | `[your-community-id]` |

## Voice & Formatting

**⚠️ FK3 RULE (April 3, 2026):** All replies must target FK Grade Level 3. Short words. Short sentences. Plain English. No organizational jargon, no esoteric jargon, no hidden-source terminology. A third grader gets it in a glance. This is a universal filter. No exceptions.

Before drafting any reply, the agent reads:
- `skills/copywriting/references/voice-fingerprint-full.md` — the founder's voice patterns
- `skills/copywriting/references/circle-post-format.md` — Circle formatting standard
- `skills/copywriting/SKILL.md` — Core copywriting rules
- `skills/protocol_transcripts/SKILL.md` — When coaching topics arise
- `skills/copywriting/SKILL.md` — When ads/funnels topics arise

## Reply Types

### WIN Posts (Topic: 🏆 WINS)
- Short casual opener: 2-5 words max ("Nice bro!" / "Let's go." / "Huge." / "Love it.")
- GPS frame: Where they were → Where they are (use onboarding data)
- ONE coaching insight — philosophy over metrics, tie to curriculum if possible
- Short close with encouragement
- **150 words MAX.** No headers, no templates, no multi-section breakdowns.
- Do NOT give KPI lists or reporting templates. Trust the member.

### QUESTION Posts (Topic: ❓ QUESTIONS)
- Reframe to show understanding of root issue
- Clear, practical answer with frameworks
- Action steps they can follow immediately
- Encouragement

### CHARGE CLEARING Posts
- Validate the work
- Acknowledge the specific charge
- Connect to business trajectory
- Encourage continuation

### GENERAL / VALUE BOMBS
- Engage with substance
- Add value beyond what was shared
- Reference relevant Protocol teachings

## Auto-Calibration Integration

When the reply drafter pushes a draft to ClickUp, it MUST also save the draft locally for the voice calibration system:

### Save Draft Locally
After generating a draft reply, save it to `/work/state/circle_drafts/{post_slug}.json`:
```json
{
  "member": "Member Name",
  "slug": "post-slug-from-circle",
  "post_id": 12345678,
  "draft": "The full proposed reply text...",
  "source": "circle_reply_drafter_cron",
  "created": "2026-04-02"
}
```

### Register for Calibration Tracking
Also add the post to `/work/state/circle_voice_calibration.json` under `tracked_posts`:
```python
import json
state_file = "/work/state/circle_voice_calibration.json"
with open(state_file) as f:
    state = json.load(f)
state["tracked_posts"][str(post_id)] = {
    "slug": post_slug,
    "member": member_name,
    "draft_file": f"{post_slug}.json"
}
with open(state_file, "w") as f:
    json.dump(state, f, indent=2)
```

This enables the `/circle/voice-calibration` cron to automatically compare the founder's actual replies against our drafts and learn from his edits.

## Dependencies

- Circle v2 Admin API (via Pipedream proxy)
- ClickUp API (via Pipedream proxy)
- Browser (for Loom video transcripts, URL reviews)
- GDrive (for Google Docs links)
- Slack (for notifications)

## ⚠️ CRITICAL: ClickUp Write Operations Need Draft Approval

**DO NOT use `pd_clickup_proxy_put` from scripts run via `uv run`.** The SDK creates drafts that need user approval — scripts can't handle the approval flow and will silently fail (returning "draft created" which looks like success).

**Correct approach for updating ClickUp task descriptions:**
1. Use the `pd_clickup_proxy_put` tool **directly** (not from a Python script)
2. This creates a draft with a `draft_id`
3. Send a `permission_request` Slack message to the founder with the draft IDs
4. Wait for approval, then `submit_draft` for each
5. Only THEN are the tasks actually updated

**What went wrong on first run (2026-04-01):** The cron ran `update_all.py` via `uv run` which called `pd_clickup_proxy_put` — it created drafts but they were never submitted. The script output "✅ Done" but descriptions were empty. the founder caught it.

## ⚠️ CRITICAL: Use `markdown_description` NOT `[member-id]` for ClickUp

**ALWAYS use `markdown_description` field when writing task descriptions.** Never use the `[member-id]` field.

- `[member-id]` = plain text. Raw characters like `*bold*`, `•`, `##` are stored and shown LITERALLY.
- `markdown_description` = parsed markdown. ClickUp converts it to rich text with real headings, bold, bullets, etc.

**What went wrong (2026-04-02):** First two attempts used `[member-id]` field — the founder saw literal `*` and `•` characters. Third attempt used `markdown_description` — proper rich text rendering.

**API call format:**
```python
pd_clickup_proxy_put(
    url=f'https://api.clickup.com/api/v2/task/{task_id}',
    json_body={"markdown_description": content}
)
```

**Markdown to use in `markdown_description`:**
- `## Heading` → renders as real Heading 2
- `**bold**` → renders as real bold
- `- item` → renders as real bullet list
- `1. item` → renders as real numbered list
- `---` → renders as real divider

**Result:** When the founder opens the task, he sees actual formatted text. When he copies the reply section and pastes into Circle, bold stays bold and bullets stay bullets.

## the founder's Propaganda Machine (Ad Architecture Framework) — FOLLOW THIS CLOSELY

the founder explicitly told Viktor (2026-04-02): "I need you to follow my propaganda machine pretty damn close."

### The Framework

| Funnel Stage | Purpose | Optimization | CTA |
|-------------|---------|-------------|-----|
| **TOF (Top of Funnel)** | Direct response. High-intent ads. Get the RIGHT people into the ecosystem. | Conversions (schedules, leads) | Book a call, VSL, landing page |
| **MOF/BOF (Middle/Bottom)** | PROPAGANDA. Content. "Oh I keep seeing this person everywhere" energy. Build familiarity and trust. | Thru-plays | NO CTA to book/buy. Let the content BE the content. |

### Key Principles

1. **TOF = The Ask.** Direct response ads that get the right people INTO the ecosystem. Some book, some don't. The point is to feed the right people in.
2. **MOF/BOF = The Propaganda.** Retarget them. "Retarget the fuck out of them." This is content. This is "I keep seeing this person everywhere." The ONLY job is to get people to CONSUME.
3. **"Consume, consume, consume."** When the right people consume enough, the conversion happens naturally. The CTA can be anything at that point (DM, book a call, whatever) because trust is built.
4. **Don't mix the two.** A "Learn More" CTA on a thru-play-optimized MOF ad turns propaganda into a direct ask. That's a mixed signal. The MAJORITY of MOF/BOF should be intended to get them to consume content, not book a call.
5. **Nuance, not absolutes.** "That's not to say that you can't have MOF stuff that has a call to action on it, but the majority of MOF & BOF should be intended to get them to consume content, not get them to book a call." the founder doesn't say NEVER — he says the MAJORITY should be consumption-focused.
6. **YouTube linking from MOF = GOOD.** "The YouTube images leading to YouTube... that's actually more aligned with what MOF should look like." Sending people to consume long-form content = propaganda done right.

### How This Applies to Circle Replies

When a member asks about ad setup, MOF/BOF strategy, or CTA decisions:
- Frame through the Propaganda Machine: TOF = ask, MOF/BOF = consume
- Use the founder's language: "propaganda," "content," "seeing this person everywhere energy"
- Don't give KPI frameworks for MOF — the signal is QUALITATIVE ("I've been seeing your ads everywhere"), not quantitative
- Focus on ONE issue at a time — don't build out the full architecture in one reply
- Keep it nuanced — "the majority should be X" not "never do Y"

### What the founder Actually Told Heather (Canonical Example)

```
nice! That's a LOT of ground covered. You should feel good about that.
Now let's clean up the MOF setup…
you've got a bit of a mixed signal happening right now.
MOF ads have ONE job: build familiarity and trust. That's it. They're propaganda. They're content. They're "oh I keep seeing this person everywhere" energy.
• When you put a "Learn More" CTA that leads to your VSL and a book-a-call page... you just turned your "propaganda" content into a direct CTA "ask"… that's not to say that you can't have MOF stuff that has a call to action on it, but the majority of MOF & BOF should be intended to get them to consume content, not get them to book a call
• MOF ads … Optimize for thru-plays (you're doing this right). But remove the "Learn More" CTA. Let the content be the content. The YouTube images leading to YouTube... that's actually more aligned with what MOF should look like.
• When the right people consume, your call to action can be anything whether it's a DM or book a call or whatever… So we need to get them to consume, consume consume
```

## Voice Calibration (Learned from the founder's Edits — 2026-04-02)

the founder heavily edited the Joseph Milewski MOF ads reply. Here's what the comparison revealed:

### Opening Energy
- **WRONG:** "Let's go, Joseph! First ads ever. That's a big milestone." (effusive, full sentences)
- **RIGHT:** "Nice bro!" (2-3 words, casual, bro-level)
- **Rule:** Openings are 2-5 words max. Never a full sentence of praise. Short acknowledgment, then get into it.

### Don't Over-Teach — Especially What You Don't Know
- **WRONG:** I gave a full metrics masterclass (CPM, thru-play rate, cost per thru-play, CTR, cost per lead/booking)
- **RIGHT:** the founder said "There's not really any specific KPIs that I look for" — the signal for MOF/BOF watering ads is QUALITATIVE ("I've been seeing your ads everywhere"), not quantitative
- **Rule:** If you're not 100% sure what the founder would actually advise on a specific topic, DON'T teach it. Give the GPS frame + encouragement and leave tactical space for the founder to fill in. Better to write 80% of a reply the founder adds to than 100% of one he has to gut.

### Coach Through Philosophy, Not Metrics
- **WRONG:** "Here are the metrics that matter: CPM, thru-play rate..." (task-oriented teaching)
- **RIGHT:** "The whole purpose of those is to basically just be present and start to indoctrinate people... those are the 'watering' ads if you recall from the post" (purpose-oriented coaching)
- **Rule:** WHY they're doing something matters more than WHAT to measure. Especially for early-stage work where data is premature and anxiety-inducing.

### Reference the founder's Own Curriculum
- the founder wrote: "if you recall from the post" — tying back to content the member has already been exposed to
- **Rule:** When a relevant Protocol teaching, Boardroom post, or the founder's content exists, reference it. Reinforces the curriculum without re-teaching. Makes the member feel like they're building on knowledge, not receiving new instructions.

### Length & Structure
- My draft: ~300 words, 4 sections with `#` headers, bullet lists, reporting template
- the founder's reply: ~175 words, 1 bold header, 2 bullets at the end
- **Rule for WIN replies:** 150 words max. GPS frame + 1-2 key insights + close. That's it. No headers, no templates, no multi-section breakdowns.

### Never Give Reporting Templates or Task Lists
- **WRONG:** "For your Circle updates: how long running, daily spend, key metrics, what you changed, screenshots"
- **RIGHT:** "Keep posting updates. I want to see the numbers. 💪"
- **Rule:** Trust the member to figure out what to share. Don't micromanage their communication. A single encouraging line beats a 5-item checklist.

### When Unsure, Leave It Out
- **Rule:** If a reply section requires knowledge of the founder's specific tactical position on something (like which KPIs matter for a specific ad type), and you don't have explicit source material (Protocol transcripts, call transcripts, the founder's prior posts), OMIT that section entirely. The GPS context and encouragement carry the reply. the founder will add his own insight when reviewing.

### a coaching client MOF Reply — Comparison (2026-04-02)

the founder shared his actual reply to Heather's "Wins & Ads" post to calibrate future ad strategy replies.

**What I drafted (WRONG):**
- ~300 words, two formal sections with `———` headers (Q1, Q2)
- Answered BOTH questions in full detail
- Created a complete DR vs Content ads framework with specific KPIs
- BLACK AND WHITE rules: "No 'Learn More' button. No link to a landing page."
- Gave specific frequency targets: "3-5X daily frequency on warm audiences"
- Full metrics list for both ad types (cost per thru-play, frequency, audience size, CPL, CPS, LP conversion rate, show rate)
- Formal, structured, reads like a training document

**What the founder actually sent (RIGHT):**
- ~175 words, one flowing section with bullets
- Addressed ONLY the MOF setup issue — skipped ad assessment question entirely
- Framed through philosophy/energy: "propaganda," "content," "oh I keep seeing this person everywhere energy"
- NUANCED position: "that's not to say you can't have MOF with a CTA, but the MAJORITY should be consumption-focused"
- Pointed out what she's doing RIGHT: "You're doing this right" (thru-plays), "that's actually more aligned" (YouTube links)
- No specific KPIs, no metrics frameworks
- Conversational, lowercase, casual — reads like a DM from a mentor

**New Rules from This Comparison:**

1. **ONE issue per reply for ad topics.** Don't try to answer every question. Focus on the most important one. the founder skipped Q2 entirely.
2. **Philosophy over mechanics.** "Propaganda" and "consume, consume, consume" > "3-5X daily frequency" and "cost per thru-play."
3. **Nuance over absolutes.** "The majority should be X" not "Never do Y." Leave room for exceptions.
4. **Affirm what they're doing right.** the founder specifically called out "you're doing this right" and "that's actually more aligned." I only told her what was wrong.
5. **Don't invent specific numbers.** I said "3-5X daily frequency" — I have no source for that being the founder's number. Don't teach metrics you're not sure the founder teaches.
6. **End with the principle, not a task list.** "We need to get them to consume, consume consume" vs my "Split them" + KPI checklist.
7. **Conversational, not clinical.** "you've got a bit of a mixed signal happening right now" vs "You're mixing two different things in one campaign."

### a coaching client Focus/Weighing Scale Reply — Comparison (2026-04-07)

the founder edited a reply about his idea-filtering framework. Key differences between draft and what he sent:

**Opening Style:**
- **WRONG:** "Hey Justin, great question." (polite, generic)
- **RIGHT:** "a coaching client yo" (casual, tags name, gets into it)
- **Rule:** For question replies, casual tag + "yo" or similar. Don't compliment the question.

**Framework Answers Must Be Actionable Instructions, Not Labels:**
- **WRONG:** "If not, it's noise." / "Fewer moving parts. More leverage."
- **RIGHT:** "If not, don't pursue it right now." / "If it adds complexity, either make it simpler or don't pursue it right now."
- **Rule:** Every answer to a framework question must tell them what to DO. "It's noise" is a judgment. "Don't pursue it right now" is a direction. "Either make it simpler or don't pursue it right now" gives two paths. Always give the action, not the label.

**Fewer Framework Points > More:**
- **WRONG:** 5 questions + bonus (included "Does it match the condition my business is actually in?")
- **RIGHT:** 4 questions + bonus (cut the abstract "condition" question entirely)
- **Rule:** Don't pad frameworks. If a point is too abstract or doesn't give a clear actionable answer, cut it. Tight > comprehensive.

**Natural Language Over Marketing Language:**
- **WRONG:** "Park it." / "Double down on what's producing."
- **RIGHT:** "Save it for later." / "Double down on what's working first."
- **Rule:** "Save it for later" is how a person talks. "Park it" is copywriter language. "Working" is simpler than "producing." Always pick the word a normal person would use.

**Product Teasers Must Be Specific:**
- **WRONG:** "Stay tuned… beta coming soon."
- **RIGHT:** "I hope to have this done this week for you for the first version"
- **Rule:** Specific timeline + personal language beats vague hype. "This week" > "soon." "For you" > generic. Also bookend product mentions — the founder referenced the tool at the end too: "And pretty soon, the thing that I'm building will automatically do this for you."

**End With Engagement, Not a Clever Line:**
- **WRONG:** "That's the whole point of the filter. Question before action." (closes conversation)
- **RIGHT:** "And pretty soon, the thing that I'm building will automatically do this for you. What do you think?" (invites reply, reinforces product)
- **Rule:** End Circle replies with engagement — a question, a prompt, something that invites the member to respond. Don't end with a mic-drop line.

**"Don't pursue it right now" > "It's noise":**
- **Rule:** the founder's edit implies the idea might be right later. "It's noise" dismisses it. "Don't pursue it right now" respects the idea while redirecting focus. This matters — members bring ideas because they care about them.

## Learnings

- Zapier already creates empty ClickUp tasks with just the member name — we UPDATE them
- Circle post body is HTML nested in: `post['body']['body']`
- Loom embeds are iframes: `https://www.loom.com/embed/VIDEO_ID`
- Some circle-activity messages link to comments (with `#comment_wrapper_XXXXX`)
- March 2026 had ~194 mentions (avg 6/day)
- Always keep processed_post_ids list capped at 200 to avoid state bloat
- **ClickUp writes from scripts silently fail** — always use direct tool calls for write operations

### GPS Model Learnings (2026-04-02)

**Client data retrieval patterns:**
- Onboarding form data: Boardroom Raw v2 sheet (`1ndr7GgD0BkxZ3m53-yy4lfJQqWYUKS0NX64ZCC0VvKM`), Client Eval tab, columns AM-AU. Search column C for client name.
- CAUTION: Form column labels don't perfectly match content. E.g., Nursultan's "biggest_worry" contains his life vision, "vision_12mo" refers to a previous question. Always read the actual content, not just the column label.
- Charge inventory: `/work/charge_inventory_all.json` — 28 clients. Search by name (some use full names like "Joey Milewski" or "Austin Reed Gillis").
- TEDi dashboard links: ActiveCampaign custom fields 46-49. Search contact by name, get fieldValues, filter for field IDs 46/47/48/49.
- Not all clients have all data. Older members (Heather, Andreas, Austin) may have no onboarding form data. Some clients don't have TEDi links set up yet.

**Client Eval row mapping (confirmed 2026-04-02):** Nursultan=3, Drexell=7, Heather=9, Joseph=12, Andreas=14, Ian=19, Brian=51, Austin=60, Justin=88. Search by name rather than hardcoding rows.

**Draft workflow for batch updates:**
- `pd_clickup_proxy_put` from scripts DOES return `draft_id` in the response content. Parse with regex `draft_id: (\S+)`.
- Batch approach: run all PUT calls from script, collect draft_ids, send ONE `permission_request` Slack message with all draft_ids, wait for approval.
- This works! Successfully batched 13 updates on 2026-04-02.

**Formatting rules (CORRECTED 2026-04-02 from the founder's side-by-side comparison):**
- `*text*` (single asterisks) = bold in Circle. USE THIS for section headers and emphasis.
- `•` (bullet character) for bullets. NOT `- ` dashes.
- NO `#` or `##` headers — Circle renders the literal `#` symbol.
- NO `**double asterisks**` — only single `*asterisks*` for bold.
- NO `>` blockquotes — Circle renders the literal `>` symbol.
- NO em dashes `—` — use ellipsis `…` everywhere.
- Compact formatting — fewer blank lines, tighter sections.
- Previous rule saying "no asterisks" was WRONG — single `*asterisks*` work perfectly in Circle for bold.

**What the founder specifically asked for in GPS replies:**
1. Reference client's onboarding form — remind them of Point A and Point B
2. Identify ACTUAL bottleneck from data, not just what they're asking about
3. If they're working on the WRONG thing, call it out (example: 90% close rate + tweaking webinar = should raise prices)
4. Specific next steps WITH RESOURCES, not just "run ads"
5. Consider emotional/behavioral patterns from charges and DM history
6. Keep it palatable — GPS recalculation, not a 76-page manual

### ClickUp Description Rendering (2026-04-02)

**Three-strike learning:** the founder had to tell us THREE times about formatting:
1. First: raw markdown characters in `[member-id]` field → literal text
2. Second: replaced with Circle-native formatting (`*bold*`, `•`) in `[member-id]` field → still literal text
3. Third: the founder showed ClickUp editor toolbar screenshot and said "use the style options"

**Root cause:** ClickUp has TWO description fields:
- `[member-id]` — plain text, no rendering
- `markdown_description` — parsed markdown → rich text

**Fix:** Always use `json_body={"markdown_description": content}` in PUT calls. Use standard markdown (`## heading`, `**bold**`, `- bullet`), NOT Circle-native formatting. ClickUp renders markdown; Circle doesn't.

**The TWO formatting systems:**
- **ClickUp task descriptions** → standard markdown via `markdown_description` field (`**bold**`, `- bullet`). NO `##` headers — use `**bold text**` instead (headers need blank lines to render, which causes double-spacing when pasted into Circle).
- **Circle "Proposed Reply" text** → Circle-native formatting (`*bold*`, `•` bullet char, `…` not `—`). This is what the founder copy-pastes.
- These are DIFFERENT. The ClickUp description contains the Circle reply, but the ClickUp description itself uses markdown for rich text rendering. When the founder copies the "Proposed Reply" section from the rendered ClickUp description, the bold/bullets carry over as rich text into Circle's editor.

**CRITICAL SPACING RULE (learned 2026-04-02):**
- NO blank lines (`\n\n`) ANYWHERE in the description. Circle adds its own paragraph spacing, so blank lines = double-spacing.
- Use single newlines (`\n`) only between all lines.
- This means NO `##` headers (they require blank lines to render) — use `**bold text**` instead.
- This means NO `---` dividers (they require blank lines to render) — just omit them.
- Bullets (`- item`) and numbered lists (`1. item`) work fine with single newlines.

## ⚠️ CRITICAL: Attribution Rules (Updated Apr 8, 2026)

1. **ALWAYS use `user_name` field** from Circle post/comment objects for member attribution. NEVER guess names from user_ids.
2. **Circle API `user_id` filter on `/posts` endpoint does NOT work** — it returns all latest posts regardless. Must paginate through all posts and filter client-side by `user_id`.
3. **Comment objects return `user_id: None`** and empty `user_name` — use the `user` nested object or `@mention` text as fallback for identifying comment authors.
4. **Known member ID mapping (verified Apr 8, 2026):**
   - uid:11542104 = Mariana Henninger
   - uid:49833941 = Seth Green
   - uid:3216358 = Vaughn Brathwaite
   - uid:3249913 = the founder
   - uid:3380215 = a coaching client
   - uid:760222 = Leah McHenry
   - uid:1803853 = Ian Almasi
   - uid:14249898 = Josephine Saffert
   - uid:265991 = Kamila Von Retteg
   - uid:53021744 = los anderson
   - uid:6001055 = Sevak Hakoyan (community_member_id: 76176525)


## Delivery Message Rule (Hardcoded April 9, 2026)

When sharing any deliverable with the founder via Slack, the Slack message MUST include a gray context block at the bottom. COMPOSITION ORDER: Build the context block FIRST (✅ prefix per action), then compose the main body, then arrange as [body, context]. This is Rule 0 + Rule 1 in company/SKILL.md. This reminder exists here because complex builds cause rule drift by send time.
