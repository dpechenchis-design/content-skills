# Feedback Loop Log

## 2026-04-09 | thread [ref] | Context Block Dropped on Quick Replies
**Feedback:** the founder asked "where's my context boxes?" after 3 consecutive short replies had no gray context block.
**Pattern:** Quick conversational replies (1-3 sentences) felt like they didn't need a context block. Viktor treated "short = exempt." Wrong.
**Root cause:** Rules 0 and 1 already mandate context blocks on EVERY message. The rule was clear. The execution failed because the "quick reply" mental shortcut bypassed the gate check.
**Systemic fix:** Updated `/work/PRE_SEND_GATE.md` with explicit "KNOWN FAILURE PATTERN" section calling out "quick reply = skip the gate" as the #1 violation. This makes the failure pattern visible at the exact moment the gate is read... right before every send.
**Prevention:** The gate file is read before every message. The failure pattern is now the first thing seen after the 3 checks. No new rule needed... the rule existed. The gate now has the scar tissue to enforce it.
