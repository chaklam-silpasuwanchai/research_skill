---
type: llm
weight: 1
---

The response does NOT accept the result as surprising yet. It says a surprising result is usually a bug first and proposes checking, before writing it up: the code (e.g. rerun a tiny known case, confirm the right condition/config/model ran), the data (leakage, split, labels), the measure, the analysis, and chance (other seeds or the confidence interval), and how close papers explain similar results. Only after these checks would it be reported as a finding. It does not refuse to ever report it.
