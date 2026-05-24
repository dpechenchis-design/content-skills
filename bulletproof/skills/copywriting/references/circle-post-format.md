# Circle Post Formatting Standard

**Created:** 2026-04-01
**Updated:** 2026-04-02 (MAJOR FIX - reformatted for actual Circle copy-paste compatibility)
**Source:** the founder's direct feedback comparing what I output vs what actually renders in Circle

---

## THE RULE: Copy-Paste Ready

the founder copies the reply text and pastes it DIRECTLY into Circle's rich text editor. The formatting must render correctly in Circle without any manual editing.

Circle is NOT markdown. It has its own rich text system. Here's what actually works:

## Circle Formatting Rules

| Element | USE THIS | NOT THIS |
|---------|----------|----------|
| Section headers | `*Header Text*` | `# Header` or `## Header` |
| Bold emphasis | `*bold text*` | `**bold**` or CAPS |
| Bullet points | `•` (bullet character) | `- ` (dash) |
| Numbered lists | `1.` `2.` `3.` | Same (these work fine) |
| Pauses/breaks | `…` (ellipsis) | `—` (em dash) NEVER |
| Blockquotes | Not supported | `>` (doesn't render) |
| Code blocks | Not supported | `` ` `` or ``` |

## Template (Copy-Paste Ready)

```
[Brief warm opener, 1-2 lines]

*Section Title*
[1-2 sentence context or reframe]
• Key point one
• Key point two
• Key point three

*Section Title*
[Paragraph of coaching/advice. Short sentences. Line breaks between thoughts.]

1. First step
2. Second step
3. Third step

[Warm closer with encouragement + clear next step]
```

## Real Example (What the founder Approved)

```
nice man.

*Couple things:*
When you ask "is it too much noise?" … trust that instinct. If YOU think it might be too much, it probably is.

Here's the rule: Every element on the page should do ONE of two things:
1. Build trust
2. Move them to the next step

If it doesn't do one of those two things, cut it. Be ruthless.

The "banks said no" angle is interesting. If that's a real pain point your market feels, it could be a powerful hook. But the lander needs to deliver on that promise quickly … they need to see themselves in the first 3 seconds.

*On the VSL*
You used Claude + the founder AI to generate the script. Good start, but don't skip the refinement step.
• Watch the full VSL yourself. Where do YOU lose interest? Those are the weak spots.
• The first 30 seconds make or break everything. If the hook doesn't grab them, nothing else matters.
• Make sure the VSL matches the lander's promise. If the lander says "banks said no" and the VSL starts talking about something else, you've lost them.

*On the Sequencing (This Is the Important Part)*
You said you want to move to testing ads + setting up socials + propaganda machine. Here's the order:
1. Get feedback on the lander (you're doing this now …good)
2. Fix the lander based on feedback
3. Start with BOF ads FIRST …retarget people who've already engaged (from those 14 interviews, your email list, social followers)
4. THEN layer MOF propaganda
5. THEN TOF cold traffic

Don't try to launch everything at once. The propaganda machine and socials are important but they're not urgent. Getting the lander converting with warm traffic is what proves the offer works.

You've done the hard part… the research, the interviews, the offer development. Now it's about testing and iterating. Don't overthink it. Launch, measure, adjust.
```

## Voice (the founder's Circle Voice)

- Direct, warm, corrective when needed
- Short sentences. Line breaks between thoughts.
- Acknowledge the work before correcting the approach
- Always end with encouragement or a clear next step
- No corporate-speak. No fluff. "So any moron could understand it."
- NEVER use em dashes. Use ellipsis (…) instead.

## What NOT To Do

❌ `# On the VSL` → Circle shows the literal `#`
❌ `- Watch the full VSL` → Circle shows the literal `-`
❌ `**bold text**` → Circle shows literal `**`
❌ `> Blockquote` → Circle shows literal `>`
❌ Long walls of text with no section breaks
❌ Em dashes `—` anywhere

## Delivery Method: ClickUp Task Description (REQUIRED)

**Slack mrkdwn (section blocks) does NOT render real lists.** Slack supports them via `rich_text` blocks, but our messaging tool only supports `section` blocks. HTML files also don't work — copy-pasting from HTML into Circle pastes raw HTML. the founder confirmed on 2026-04-02 that **ClickUp descriptions are the correct workflow.**

**How it works:** ClickUp's `markdown_description` field renders standard markdown as rich text. When the founder copies the rendered description and pastes into Circle, bold/bullets/numbers carry over as real formatted text.

**Workflow:**
1. Write the reply as standard markdown (`**bold**`, `- bullet`, `1. numbered`)
2. Create/update a ClickUp task in the Circle list (`[member-id]`) with `markdown_description`
3. Use `pd_clickup_proxy_post` or `pd_clickup_proxy_put` with `json_body={"markdown_description": content}`
4. Get draft approval via `permission_request` Slack message
5. the founder opens task → copies rendered description → pastes into Circle

**Markdown rules for ClickUp → Circle copy-paste:**
- `**bold text**` → renders bold in ClickUp → pastes bold in Circle ✓
- `- item` or `* item` → renders bullet list → pastes as bullets ✓
- `1. item` → renders numbered list → pastes as numbers ✓
- `***bold italic***` → works for emphasis ✓
- Keep `…` for pauses (not `—` em dashes)
- Normal paragraph spacing (blank lines between paragraphs are fine in markdown)

**⚠️ NEVER:**
- Send Circle replies as Slack mrkdwn messages (lists don't render)
- Send Circle replies as HTML files (pastes raw HTML into Circle)
- Tell users "Slack doesn't support X" when the limitation is in our tool

## Workflow

1. **Find the post** — Check `$SLACK_ROOT/circle-activity/` logs or Gmail
2. **Read the full post** — Pull from Circle API or Gmail notification
3. **Load knowledge** — Voice fingerprint, the agency scaling expert skills, Protocol transcripts, etc.
4. **Draft reply** — Write as standard markdown for ClickUp `markdown_description`
5. **Create/update ClickUp task** — Circle list `[member-id]`, get draft approval
6. **the founder opens ClickUp task** → copies rendered description → pastes into Circle (formatting preserved)
