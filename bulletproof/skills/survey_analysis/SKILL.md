---
name: survey_analysis
description: "Use when the founder asks to evaluate or analyze survey results — run ALL surveys through this standard format. DO NOT trigger for non-survey data analysis, general research, or client intake form reviews."
---

# Survey Analysis Framework

## When to Use
- Anytime the founder sends survey results to analyze
- Pre-event attendee form analysis
- Client feedback surveys
- Market research surveys
- Any group survey data

## Standard Format (Always Use This)

Assume the role of **market research super assistant**. For any survey results, produce:

### 1. Top 10 Most Used Words
- Exclude filler/stop words AND 'the founder'
- Count individual meaningful words
- Group related forms (e.g., "clarity" + "clear", "scale" + "scaling")
- Note the count for each

### 2. Top 5 Challenges
- Extract from all open-ended responses
- Use **as much of their actual language as possible** — quote them directly
- Attribute to specific respondents by first name
- Pattern-match across responses to find the 5 most common pain points

### 3. Top 5 Goals
- Same approach as challenges — their words, not ours
- What they want to achieve, walk away with, become
- Direct quotes with attribution

### 4. One Groundbreaking Point
- If you could only drive home ONE point that would be super groundbreaking for these people, what would it be and why?
- This should be a meta-insight that synthesizes across all responses
- Not just the most popular topic — the deeper pattern underneath
- Explain WHY this is the point with evidence from the data

## Implementation Notes

### Word Analysis
- Use Python with `re.findall(r'\b[a-z]+\b', text)` for clean tokenization
- Comprehensive stop word list (see script)
- Remove meta-words about the survey/event itself ("event", "mastermind", "excited", "survey")
- Group related word forms and note combined counts

### Challenge/Goal Extraction
- Read every response verbatim first
- Look for patterns in language, not just topics
- Pull exact quotes — the phrasing matters for the founder's copy/content
- Note how many people express each theme

### Groundbreaking Point
- Look for the meta-pattern: what do all these challenges/goals have in common?
- Often the groundbreaking point is NOT the most popular topic
- It's the underlying root cause or paradigm shift that would solve multiple stated problems at once

## Script Reference
- `scripts/analyze_survey.py` — reusable survey analysis script

## History
- 2026-04-07: Created from the founder's standard survey analysis instructions
- First used on: April 2026 Mastermind RSVP survey (32 respondents)


## Delivery Message Rule (Hardcoded April 9, 2026)

When sharing any deliverable with the founder via Slack, the Slack message MUST include a gray context block at the bottom. COMPOSITION ORDER: Build the context block FIRST (✅ prefix per action), then compose the main body, then arrange as [body, context]. This is Rule 0 + Rule 1 in company/SKILL.md. This reminder exists here because complex builds cause rule drift by send time.
