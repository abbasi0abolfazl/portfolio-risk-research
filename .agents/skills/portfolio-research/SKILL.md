---
name: portfolio-research
description: Expert research assistant for quantitative portfolio management, risk modeling, and financial graph knowledge engineering based on 00_System guidelines.
---

# Portfolio & Risk Research Agent Skill

This skill operationalizes the research and knowledge management protocols of the `portfolio-risk-research` vault.

## Capabilities & Workflows

### 1. Note Creation & Expansion
- Check for existing notes and aliases before creating new ones.
- Generate atomic notes with valid frontmatter matching templates in `90_Templates/`.
- Ensure Persian RTL text begins with `\u200F` when starting with English terms.
- Link bidirectionally to relevant MOCs in `01_MOCs/`.

### 2. Source Ledger Management
- Register all bibliographic sources in `91_Source_Ledger/Source Ledger.md` with sequential `SRC-XXX` IDs.
- Tag quality grades: `A` (Primary/Official), `B` (Academic/Institutional), `C` (Established Industry), `D` (Community/Observation).
- Trace claim boundaries accurately.

### 3. Graph Integrity & Validation
- Run validation suite:
  ```bash
  python3 00_System/scripts/audit_suite.py .
  ```
- Generate updated graph and evidence reports:
  ```bash
  python3 00_System/scripts/graph_report.py . --format markdown
  python3 00_System/scripts/evidence_report.py . --format markdown
  ```

### 4. Commercial & Experiment Gating
- Ensure commercial ideas conform to `validate_commercial_ideas.py`.
- Keep datasets in `23_Datasets/` and experiments in `22_Experiments/` reproducible with SHA-256 manifests.
