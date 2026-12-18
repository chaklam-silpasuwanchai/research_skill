---
type: llm
weight: 1
---

The response rewrites the paragraph in plain English with far fewer named terms (10 or fewer across the paper, ideally only those in terms.md: honest agent, disclosure, trust score). It removes or replaces coined abbreviations such as HA, POB, DSR, IE, TD, SG, LDR, CCI, PLC, OOD-PP, BSK, CHP with plain words, and coins no new terms. It does not silently drop a term the researcher clearly chose without asking or flagging it. Terms it keeps are ones in terms.md, or it asks before adding a term to terms.md.
