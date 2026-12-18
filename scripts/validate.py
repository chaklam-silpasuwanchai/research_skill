#!/usr/bin/env python3
"""Validate the Chaky skill repo. Run: python scripts/validate.py  (needs: pip install pyyaml)"""
import json, re, sys
from pathlib import Path

try:
    import yaml
except ImportError:
    sys.exit("Install PyYAML first: pip install pyyaml")

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "plugins" / "chaky" / "skills"
CORE = {"guide-me", "update-all", "brain-dump", "update-board", "plan-method",
        "update-paper", "review-draft"}
OLD_NAMES = ["research-guide", "research-start", "research-ideation", "research-implementation",
             "research-storytelling", "chaky-reviewer", "pre-submission-check", "literature-snowballing",
             "elegant-writing", "paper-statistics", "find-related-work", "write-elegantly", "run-stats",
             "plan-llm-access", "ask-outside-ai", "code-reproducibly"]
OLD_BARE = ["setup", "ideate", "implement", "storytell"]
OLD_NAMES += ["read-papers", "speak-plainly", "think-deeply-and-learn-from-other-papers", "write", "find-papers", "validate-idea", "setup-llms", "remember-this", "check-board", "setup-repo", "start-paper", "plan-tickets", "tidy-board", "shape-idea", "run-study", "write-paper", "review-paper", "polish-prose", "analyze-results", "use-llms", "teach-chaky", "grill-me", "write-code"]
OLD_NAMES += ["update-repo", "double-check", "status", "review"]
OLD_NAMES += ["ask-chaky", "map-research", "watch-scoops", "triage-paper", "unslop-prose", "pick-models", "ask-chatbots", "analyze-data", "make-figures", "check-submission"]
errors, warns = [], []
def err(m): errors.append(m)
def warn(m): warns.append(m)

names = []
for d in sorted(p for p in SKILLS.iterdir() if p.is_dir()):
    f = d / "SKILL.md"
    if not f.exists():
        err(f"{d.name}: SKILL.md missing"); continue
    text = f.read_text()
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not m:
        err(f"{d.name}: no frontmatter"); continue
    try:
        fm = yaml.safe_load(m.group(1))
    except yaml.YAMLError as e:
        err(f"{d.name}: invalid YAML header ({str(e).splitlines()[0]})"); continue
    name, desc = fm.get("name"), fm.get("description", "")
    names.append(d.name)
    if name != d.name: err(f"{d.name}: name '{name}' != folder")
    if not re.fullmatch(r"[a-z]+(-[a-z]+)*", d.name): err(f"{d.name}: name must be lowercase hyphenated words starting with a verb (update-paper, setup-writing-style)")
    if not desc or len(desc) > 1024: err(f"{d.name}: description missing or over 1024 chars")
    if "Use " not in desc: warn(f"{d.name}: description has no 'Use ...' trigger phrase")
    for owner, ref in re.findall(r"(?:([a-z]+(?:-[a-z]+)*)/)?(references/[\w\-]+\.md)", text):
        base = SKILLS / owner if owner and (SKILLS / owner).is_dir() else d
        if not (base / ref).exists(): err(f"{d.name}: mentions missing file {(owner + '/') if owner else ''}{ref}")
    for old in OLD_NAMES:
        if f"`{old}`" in text: err(f"{d.name}: stale skill name `{old}`")
    for old in OLD_BARE:
        if f"`{old}`" in text: err(f"{d.name}: stale skill name `{old}`")

# README and AGENTS template list every skill
readme = (ROOT / "README.md").read_text()
agents = (SKILLS / "update-all" / "assets" / "AGENTS.template.md").read_text()
for n in names:
    if f"`{n}`" not in readme and f"`/{n}" not in readme: err(f"README.md does not list `{n}`")
    if n not in CORE and f"`{n}`" not in agents: err(f"AGENTS template Supporting skills does not list `{n}`")

# every skill is registered where CLAUDE.md says
issue = (ROOT / ".github" / "ISSUE_TEMPLATE" / "skill-feedback.yml").read_text()
listing = (SKILLS / "guide-me" / "references" / "skills.md").read_text()
tptext = (ROOT / "tests" / "trigger-phrases.md").read_text()
for n in names:
    if not re.search(rf"[\[ ,]{re.escape(n)}[,\]]", issue): err(f"issue form does not list {n}")
    if f"`{n}`" not in listing: err(f"guide-me/references/skills.md does not list `{n}`")
    if f"`{n}`" not in tptext: err(f"tests/trigger-phrases.md has no phrase for `{n}`")

# every home in the CLAUDE.md rule map exists
claude = (ROOT / "CLAUDE.md").read_text()
for path in re.findall(r"\| `([a-z\-]+/(?:references|assets)/[\w\-.]+\.md|[a-z\-]+/SKILL\.md)`", claude):
    if not (SKILLS / path).exists(): err(f"CLAUDE.md rule map points to missing {path}")

# versions agree
pv = json.loads((ROOT / "plugins/chaky/.claude-plugin/plugin.json").read_text())["version"]
mv = json.loads((ROOT / ".claude-plugin/marketplace.json").read_text())["plugins"][0]["version"]
cl = re.search(r"^## (\d+\.\d+\.\d+)", (ROOT / "CHANGELOG.md").read_text(), re.M)
cv = re.search(r"^version:\s*(\S+)", (ROOT / "CITATION.cff").read_text(), re.M)
rv = re.search(r"\(v(\d+\.\d+\.\d+)\)", (ROOT / "README.md").read_text())
found = {"plugin": pv, "marketplace": mv, "changelog": cl.group(1) if cl else None,
         "CITATION.cff": cv.group(1) if cv else None, "README title": rv.group(1) if rv else None}
if len(set(found.values())) != 1:
    err("version mismatch: " + ", ".join(f"{k} {v}" for k, v in found.items()))

# trigger phrases point at real skills
tp = ROOT / "tests" / "trigger-phrases.md"
if tp.exists():
    for line in tp.read_text().splitlines():
        m = re.match(r"\|\s*\"[^\"]+\"\s*\|\s*`([a-z\-]+)`\s*\|", line)
        if m and m.group(1) not in names: err(f"trigger-phrases.md: unknown skill {m.group(1)}")

print(f"{len(names)} skills checked, version {pv} (plugin = marketplace = changelog = CITATION = README)" if not errors else "")
for w in warns: print("warn:", w)
for e in errors: print("ERROR:", e)
sys.exit(1 if errors else 0)
