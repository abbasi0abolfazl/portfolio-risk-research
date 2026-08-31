---
name: portfolio-research-rules
description: Rules and quality gates for the Portfolio and Risk Management Research OS vault.
always_on: true
---

# Portfolio & Risk Research Agent Rules

1. **Anti-Hallucination & Provenance**:
   - Any financial claim, model formula, dataset spec, or empirical statement must trace to a verified `SRC-XXX` ID in [[Source Ledger]].
   - If a source is uninspected or partial, mark `verification_status: unverified`.
   - Never mark `evidence_required: false` on concept, paper, book, person, tool, observation, or commercial notes.

2. **Note Frontmatter**:
   - Mandatory keys: `type`, `domain`, `maturity`, `importance`, `confidence`, `created`, `updated`, `aliases`, `tags`, `sources`, `related`, `verification_status`.
   - Valid maturity values: `seed`, `developing`, `evergreen`, `needs-review`, `deprecated`.

3. **Bilingual & RTL Formatting**:
   - For Persian text lines starting with Latin words or symbols, prepend Unicode Right-to-Left Mark (`\u200F` / `‏`).

4. **Zero Orphan & Zero Broken Links**:
   - Always connect new notes to their domain MOC (`01_MOCs/`) and related notes.
   - Run `python3 00_System/scripts/validate_vault.py .` and `python3 00_System/scripts/audit_suite.py .` after modifications.
