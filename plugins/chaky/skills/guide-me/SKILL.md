---
name: guide-me
description: Start here for a paper project, or after time away. Reads the paper first, catches you up, says what needs attention, suggests which skill could help next and why, and lets you choose. Also progress, advisor update, and retro. Use for "guide me", "ask Chaky", "what next", "where am I", "what can you do", "show my progress", "retro", "catch me up", "it's been a while", "status".
---

# Guide Me

The researcher remembers one phrase. **They lead; you suggest.** Never start a skill on your own.
```
Stage: idea testing. Needs attention: your intro is out of date (the question changed Tuesday).
Top tasks: try two pilot versions · decide participant count · plan analysis
Suggested: /update-paper intro (about 20 min). Or: /plan-method pilot
Which one, or something else?
```

## 1. Look
- No project → suggest `update-all`. No board → `update-board`.
- Read the **paper first** (the source of truth), then everything: `current_status.md`, the whole board, all of `log.md`, `terms.md`, `review.md`, `results/`, and `git log`.
- **Been away** (last log 7+ days ago, or "catch me up")? Lead with five lines at most: last here (date) · since then (commits, results, closed tickets) · now (stage, top ticket) · needs you (at most three, most urgent first) · suggested skill. 14+ days → also suggest `/update-board`.
- **Behind?** Suggest `update-all` first if: no `full update` for 7+ days, results newer than the paper, `⚠ stale` rows, or an old `AGENTS.md`.
- First time or "what can you do?" → show `references/skills.md`.

## 2. Suggest (one skill + up to two others, then wait)
**You drive:** the top ticket and the skill for it. **Let me lead:** show the top 3 tickets and wait.

| Situation | Suggest |
|---|---|
| Thoughts still in their head | `brain-dump` |
| Suspects overlap; "is this novel?"; a paper they found; results contradict the idea | `update-paper` |
| What to change and measure, participants, pilots, runs | `plan-method` |
| Writing: the story, a section, stats, figures, reviewer replies | `update-paper` |
| Draft changed; citations; "can I submit?" | `review-draft` |
| Recap, forgotten or messy tasks | `update-board` |
| Files or paper behind the latest work; after a big change; before sharing or submitting; "check everything" | `update-all` |
| Not happy with what was proposed; wants other paths | `think-deeply` |
| One answer too technical / still lost | `clarify` / `teach-me` |
| Wants Chaky to always talk simpler, in their language | add it to `preferences.md` ("always...") |
| Writing voice / AI models and labeling | `setup-writing-style` / `plan-method` |
| Anything ⚠ stale | fix it first |

## 3. Modes (`references/modes.md`)
**Show progress** · **Advisor update** · **Retro**.

## 4. Close the session
Run the quick sync in `AGENTS.md`. No full board check for 7+ days → suggest `/update-board`. One mindset nudge (rotate, never nag). "Guide me" picks up here next time.
