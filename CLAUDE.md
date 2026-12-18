# Working on the Chaky repo

This repo is the Chaky plugin itself (skills in `plugins/chaky/skills/`), not a student paper project.

## Every change
1. **Bump the version** in `plugins/chaky/.claude-plugin/plugin.json`, `.claude-plugin/marketplace.json`, `CITATION.cff`, and the README title. PATCH for wording or fixes, MINOR for a new skill or changed behavior.
2. Add a `CHANGELOG.md` entry under the new version.
3. Run `python scripts/validate.py` (needs `pyyaml`); it must pass.
4. Commit, push, open a pull request, and merge it.

## Skill rules
- No word limits. Keep each `SKILL.md` lean: trim only when the meaning stays; put long detail in its `references/`.
- The human leads: skills suggest other skills, never start them; ask first only for critical steps.
- Plain words; the student's own terms.
- A new or renamed skill also goes in the README table, `guide-me/references/skills.md`, the `AGENTS.md` template (supporting skills), `tests/trigger-phrases.md`, and the issue form.

## One rule, one home
Each rule lives in exactly one file; everything else points to it. Add a new rule to its home and update this map; never copy it.

| Rule | Home |
|---|---|
| Principles (they lead, don't just agree, tickets, learn from papers, root cause, novelty and rigor, honest and reproducible, write so no one asks, remember, tidy, the paper is the source of truth) | `update-all/assets/AGENTS.template.md` (one line each) |
| Finding and reading papers, recency, top venues, the one difference | `update-paper/references/papers.md` |
| Writing: plain English, coherence, consistent terms, don't invite questions, elements of style | `update-paper/references/writing.md` |
| What goes in each section | `update-paper/references/sections.md` |
| Learning how close papers argue (intro, method, discussion) | `update-paper/references/argument.md` |
| Response to reviewers | `update-paper/references/response.md` |
| Framing and novelty claims | `update-paper/references/framing.md` |
| Tables and figures | `update-paper/references/figures.md` |
| Rigor, validity, fairness | `plan-method/references/rigor.md` |
| Checking unexpected results before calling them surprising | `plan-method/references/rigor.md` |
| Confirming the researcher's hypothesis | `plan-method/SKILL.md` |
| Validating AI-based measures (simulated users, LLM judges, trackers, checkers) | `plan-method/references/ai-measures.md` |
| Default scope: no focus → everything, not just recent (`review-draft`, `update-paper`, `update-board`, `update-all`) | each skill's own `SKILL.md` |
| Citation checking | `review-draft/references/citations.md` |
| Root cause in depth, 360° look | `think-deeply/SKILL.md` |
| Lab vocabulary | `update-all/assets/lab-terms.md` |
| Cleanup | `update-all/references/cleanup.md` |

