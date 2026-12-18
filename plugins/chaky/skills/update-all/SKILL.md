---
name: update-all
description: Sets up your paper project, or checks and updates everything from the ground up - code, numbers, plan, paper (the source of truth), notes, and board - and cleans up clutter. Use for "set up my paper", "update everything", "double check everything", "check everything from scratch", "recheck my code", "is my paper up to date", "clean up my repo", or /update-all chi or nlp.
---

# Update All

No `AGENTS.md` or `components/` → **Set up**; loose files only → **Adopt**; otherwise → **Update all**. Focus `chi`/`nlp` (new), or narrow an update: `code`, `numbers`, `paper`, `notes`, `cleanup`.

## Set up (new project)
1. Ask one at a time: the question (one line), CHI or ACL/NeurIPS, venue and deadline, GitHub or local, explanation language, suggest-or-wait.
2. `git init`. Folders from `references/components.md`, nothing extra. Copy `assets/` templates into `components/`. Root: `.gitignore`, `README.md`, `AGENTS.md`, `CLAUDE.md` containing `@AGENTS.md`. Secrets in `.env`. Lab defaults (`assets/lab-defaults.md`) into `AGENTS.md`; lab terms: Core of `assets/lab-terms.md` into `terms.md`, full file to `components/`.
3. Fetch this year's official venue template into `paper/`. Install the leak guard (`assets/pre-commit.sh` → `.git/hooks/pre-commit`).
4. Commit. Seed the board (`update-board` seed list), show the top 3, mention once that a Claude Code mod can keep it beside the chat, show `references/mindsets.md`, suggest `brain-dump`.

## Adopt
Show a mapping, ask, then move.

## Update all (from the ground up)
Always the whole project, not just recent changes. Each layer is checked against the one below it, following each skill's own rules.
1. **Code:** result-deciding code has a tiny test, and tests pass. What ran matches the plan (conditions, configs, models, prompts, seeds; deviations logged). No leakage (`plan-method/references/rigor.md`). The one command reruns everything: rerun on a small case.
   - **Changed a detector, parser, or rule?** Run old and new over every past input; read every case whose result changes; accept only if each change is a fix. *E.g. a new "current age" pattern would have dropped "current age is 40"; the diff caught it before any run.*
   - **Version labels match the code** that produced each output; bump them on every change. *E.g. v9 code ran under a "v8c" label.*
   - **Edited a shared prompt?** Compare format-error rates before and after. *E.g. one wording change took them from 4% to 48%.*
2. **Numbers:** recompute every reported number from raw data with the script (`update-paper/references/stats.md`). Not as expected → `rigor.md` (*When results are unexpected*).
3. **Plan:** the five musts and the decision table (`plan-method`); each hypothesis confirmed with the researcher.
4. **Paper (source of truth):** every section, table, and figure against steps 1-3; rewrite what is off with `update-paper` rules (numbers, terms, framing, title). Check every citation (`review-draft/references/citations.md`). `⚠ stale: <why>` only for what can't be rewritten yet. Flag a newer venue template.
5. **Notes:** add any missing folder or file from the templates (never overwrite their content); refresh `AGENTS.md` (keep venue, mode, language, lab defaults) and both lab-terms copies; bring every file in `components/` in line with the paper. **Never touch `preferences.md`.**
6. **Cleanup** (`references/cleanup.md`): safe junk (caches, LaTeX build files, `.DS_Store`, empty folders) → clean and tell; their work (stray files, `_v2`/`final` copies, big files) → ask first.
7. **Board:** a full `update-board`.

```
Checked: code ✅ · numbers ❌ 2 fixed · plan ✅ · citations ❌ 1 not found · board ✅
Paper: rewrote method, results · ⚠ discussion waits on pilot 2
Cleaned: 14 LaTeX build files · 3 caches
Needs you: possible bug in scorer.py behind Table 3 (cause: ...) → fix and rerun? · method_v2.tex → keep the newest?
Next: /review-draft for the reviewer panel
Say "undo" to reverse any line.
```
Log it as `full update`, then commit.

## Critical (ask first)
A full or paid rerun; fixing code behind a result (show the cause first); moving, renaming, or deleting their files; replacing the venue template; the first GitHub push.
