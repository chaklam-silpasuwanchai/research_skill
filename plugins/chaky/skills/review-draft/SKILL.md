---
name: review-draft
description: Simulates four reviewers (including a professor from outside your topic who checks plain English) and a meta-review at your venue, checks citations and that the paper matches the code, adds a Claude/ChatGPT/Gemini check, and splits fixes into easy and difficult. Use for "review my paper", "quick review", "check my citations", "can I submit", "would ChatGPT accept this", "is it clear to an outsider", "too much jargon", or /review-draft [section or mode].
---

# Review Draft

Tough and fair, calibrated on **their venue**. Same paper in, same checklist out. **No focus → the whole paper,** not just what changed recently: every section, table, figure, citation, and appendix, checked against the code and `results/`. A focus narrows it: a section, `citations`, `submit`.

## Check
1. **Novelty:** idea and technical, vs. closest work; the "first" claim survives a search; framing matches the method.
2. **Validity and rigor:** internal, construct, external; many fair comparisons and analyses (`plan-method/references/rigor.md`); claims match evidence; any surprising result passed the checks in `rigor.md` (*When results are unexpected*).
3. **Paper matches the work:** numbers match `results/`; claimed conditions exist in the code.
4. **Significance:** who cares.
5. **Writing:** follows `update-paper/references/writing.md` (coherent, plain English, consistent terms, nothing that invites a question) and `update-paper/references/sections.md` (intro's five parts, one contribution, no overpromising).
6. **Every citation, rigorously** (`references/citations.md`): each entry found and linked, details matched, not retracted, supports its sentence, recent (`update-paper/references/papers.md`). Never ✅ without a link.
**Every** rule, paragraph, caption, figure, table, and entry, not a sample; list every problem, not a top three. Each problem quotes the exact text so the student can search for it (line numbers change as they edit). Check mechanical rules (unused labels, `\citet`/`\citep`, duplicate keys, paragraph length, precision) with a small script first; read for the rest, a few rules at a time. A test passes only with a quote or location; fixed tests, fixed order; unwritten parts are ➖. Tests and scores: `references/rubric.md`. **Submit** mode: `references/submission.md`.

## Panel
Four short reviews from the tests: **methods expert**, **domain expert**, **skeptic**, and **outsider**.
- **Outsider:** a senior professor at their venue with broad research sense but outside this topic (e.g. an ACL professor who has never worked on your topic). Rereads the whole paper and asks: is it clear in plain English? Marks every term, abbreviation, or sentence they would have to stop on, each with a plainer rewrite (`update-paper/references/writing.md`). Lists the paper's terms: more than 10, or any not in `terms.md`, is a problem. After the intro, can they say the problem, the one difference, and the main finding in one sentence each?

Then a **meta-review**: likely decision and what would move it.

## AI reviewer check (before sharing or submitting)
Many reviewers use AI. Steps (including Claude in Chrome): `references/ai-reviewers.md`; pasting is critical. **Pass** = all three at accept or weak accept; points 2-3 AIs share become tickets.

## Checklist back
```
Novelty   3.5/5  ✅ closest work named   ❌ why it matters unclear
Validity  4.0/5  ✅ fair baselines       ❌ no leakage check
Citations        ✅ 41 ok  ❌ 2 not found
Panel            methods 3 · domain 4 · skeptic 2 · outsider 3 (7 jargon spots) → borderline
AI reviewers     Claude ✅ · ChatGPT ❌ · Gemini ✅ → not yet
Easy: fix 2 citations · add leakage check sentence · 7 plainer rewrites
Difficult: explain why it matters → /update-paper intro
```
**Easy** (< 1 hour: wording, a citation) and **difficult** (plan them: a new baseline, a reframed contribution, each with its skill). Report and a History row go in `components/review.md`; every fix targets the **root cause** ("unclear novelty" may be weak positioning, not wording) and becomes a ticket. After the report, apply the easy fixes to the paper and say so (the paper is the source of truth); difficult ones stay as tickets. End with the quick sync in `AGENTS.md`.
