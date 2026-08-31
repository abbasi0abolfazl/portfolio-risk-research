---
type: observation
domain: system
maturity: developing
importance: high
confidence: high
created: 2026-08-23
updated: 2026-08-31
aliases: [Evidence Debt]
tags: [system, provenance, research-quality]
sources: []
related: [[Source Ledger]], [[Research Backlog]], [[Knowledge Gaps]], [[Graph Health]]
verification_status: verified
---

# Evidence Debt

Snapshot produced by `python3 00_System/scripts/evidence_report.py . --format markdown` on 2026-08-31:

- 352 researched notes (system reports excluded)
- 332 evidence-eligible notes (`evidence_required` is not `false`)
- 151 notes explicitly marked `unverified`
- 49 evidence-eligible notes with no `SRC-*` ID in frontmatter
- 0 notes marked `verified` but without source IDs
- 0 high-importance evidence-eligible notes without source IDs

## Interpretation

This is not a claim that all such notes are false. It is an auditable queue: important claims need provenance before being relied upon for investment, regulation, product or commercial decisions. A source ID supplies traceability, not automatic truth. Navigation MOCs, templates, empty evidence logs, question lists and scoring/protocol scaffolds use `evidence_required: false`; they are deliberately excluded from source debt and must never be treated as evidence.

## Ledger coverage

The current report finds 161 source IDs in the ledger and 161 referenced source IDs, with no unknown or unreferenced IDs. This checks traceability coverage only; it does not validate a source's quality or the correctness of a claim.

## Remediation tranches

Tranche 2 & 3 completed on 2026-08-31: `SRC-130`–`SRC-132` add open-source tools (CVXPY, Qlib, OpenBB); `SRC-133`–`SRC-135` add regulatory and institutional reports (BCBS 239, IMF GFSR, BIS Credit Risk); `SRC-136`–`SRC-140` establish foundational researchers and risk theorists (Markowitz, Sharpe, Fama, Taleb, López de Prado); `SRC-141`–`SRC-145` add historical case studies (LTCM, 2008 GFC, 2010 Flash Crash, Archegos, UK LDI); `SRC-146`–`SRC-149` add emerging trends (Generative AI, DeFi AMMs, Alternative Data, Quantum Computing); `SRC-150`–`SRC-152` add foundational books (Hull, Grinold & Kahn, Meucci); `SRC-153`–`SRC-155` add seminal papers (Black & Scholes 1973, Meucci 2008, López de Prado 2016); `SRC-156`–`SRC-158` add specialized python toolkits (`arch`, `statsmodels`, `pyfolio`); `SRC-159`–`SRC-161` add formal Iran market regulatory instruments (Islamic Treasury Bills - Akhza, GAM Certificates, Gold ETFs). Zero verified notes without source IDs are maintained across the knowledge graph.

1. Add primary methodology sources for performance metrics and backtesting.
2. Add official methodology sources for risk metrics and derivatives where applicable.
3. Downgrade any claim whose source cannot be established to `unverified`.
4. Re-run validator and evidence report after every sourced research cycle.
