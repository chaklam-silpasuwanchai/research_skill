# Maintainers

## Publish (once)
1. Replace `Chaklam Silpasuwanchai` and `chaklam-silpasuwanchai` in `README.md`, `WELCOME.md`, `plugins/chaky/.claude-plugin/plugin.json`, and `.claude-plugin/marketplace.json`.
2. Make the GitHub repo **public** (`chaklam-silpasuwanchai/research_skill`). The marketplace inside is also named `research_skill`, so install commands use `chaky@research_skill`. If you rename either, update `README.md`, `WELCOME.md`, `CITATION.cff`, and both JSON files.
3. On a clean machine, follow the README exactly. Fix anything that confuses you first.
4. Run one real paper through `guide-me` (start, idea, a pilot, a review).

## Release
- **Every update bumps the version.** `0.MINOR.PATCH` until tested with real students, then `1.0.0`. MINOR = new skill or changed behavior. PATCH = wording or bug fixes.
- Bump in `plugin.json`, `marketplace.json`, `CITATION.cff`, and the README title; add a `CHANGELOG.md` entry; push. `scripts/validate.py` checks they match, and CI fails a pull request without a bump. Students run `/plugin marketplace update research_skill` and `/plugin update chaky@research_skill`.

## Add or improve skills
- Students say "always do X" and Chaky saves it in their project's `components/preferences.md`. Ideas for everyone come in through the Skill feedback issue form.
- New skills: a verb-noun name (two hyphenated words; a single verb like `clarify` is allowed), lean `SKILL.md`, registered everywhere `CLAUDE.md` lists (the validator checks), plus a changelog entry.
- Plugin skills are overwritten on update. Per-student preferences live in each project's `components/preferences.md`, not in the skills.

## Customize for your lab (once)
Edit `plugins/chaky/skills/update-all/assets/lab-defaults.md` (preferred venues, meeting rhythm, sign-off, data and AI-use policy). `update-all` copies it into each student's `AGENTS.md`.

## Checks
- `python scripts/validate.py` (needs `pip install pyyaml`): headers, names, every skill registered (README, AGENTS, guide-me list, trigger phrases, issue form), rule-map homes, versions, stale names. GitHub Actions runs it on every push.
- `python tests/check_project.py <project> --type chi|nlp`: checks a student project folder.
- `claude plugin eval plugins/chaky --no-publish`: runs the 11 behavior tests in `plugins/chaky/evals/` with and without Chaky (about $1 for one run each: add `--runs 1`). Each test is a prompt plus a plain-English pass rule judged by a small model. Add a test when you add a rule that matters.
- `tests/scenarios.md`: scripted practice runs to do by hand before each release. `tests/trigger-phrases.md`: which phrase should reach which skill.

## Test checklist before each release
- [ ] `scripts/validate.py` passes
- [ ] `claude plugin eval plugins/chaky --no-publish` passes (with Chaky better than without)
- [ ] The scenarios in `tests/scenarios.md` pass
- [ ] Install works on macOS and Windows
- [ ] "guide me" in an empty folder creates the CHI and ACL/NeurIPS layouts correctly
- [ ] A quick `review-draft` run gives the same results twice on the same draft
- [ ] No secrets or participant data end up in git
