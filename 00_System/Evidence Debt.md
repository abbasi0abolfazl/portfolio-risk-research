---
type: observation
domain: system
maturity: developing
importance: high
confidence: high
created: 2026-08-23
updated: 2026-08-23
aliases: [Evidence Debt]
tags: [system, provenance, research-quality]
sources: []
related: [[Source Ledger]], [[Research Backlog]], [[Knowledge Gaps]], [[Graph Health]]
verification_status: verified
---

# Evidence Debt

Snapshot produced by `python3 00_System/scripts/evidence_report.py . --format markdown` on 2026-08-23:

- 319 researched notes (system reports excluded)
- 300 evidence-eligible notes (`evidence_required` is not `false`)
- 149 notes explicitly marked `unverified`
- 49 evidence-eligible notes with no `SRC-*` ID in frontmatter
- 0 notes marked `verified` but without source IDs
- 0 high-importance evidence-eligible notes without source IDs

## Interpretation

This is not a claim that all such notes are false. It is an auditable queue: important claims need provenance before being relied upon for investment, regulation, product or commercial decisions. A source ID supplies traceability, not automatic truth. Navigation MOCs, templates, empty evidence logs, question lists and scoring/protocol scaffolds use `evidence_required: false`; they are deliberately excluded from source debt and must never be treated as evidence.

## Ledger coverage

The current report finds 129 source IDs in the ledger and 129 referenced source IDs, with no unknown or unreferenced IDs. This checks traceability coverage only; it does not validate a source's quality or the correctness of a claim.

## First remediation tranche

Completed on 2026-08-23: `SRC-028`–`SRC-052` add primary or official provenance for core theory, performance, execution, allocation and factor notes. `SRC-053`–`SRC-056` add books for Monte Carlo, time series, optimization and statistics; `SRC-057`–`SRC-058` record open-source tools; `SRC-059`–`SRC-061` provide bounded foundations for EVT, contagion and market microstructure; `SRC-062`–`SRC-064` cover causal inference, probability and stochastic processes; `SRC-065`–`SRC-068` add risk attribution, climate-scenario, uncertainty and linear-algebra provenance. `SRC-069` is a non-official reproduction of the ۱۳۸۴ securities law and is deliberately limited to a regulatory-perimeter note; `SRC-070`–`SRC-072` bound Omega, DCC covariance and mental accounting claims; `SRC-073`–`SRC-074` cover return-distribution stylized facts and valuation methods; `SRC-075`–`SRC-077` establish bounded provenance for FX taxonomy, commodity-futures total return and gold risk language; `SRC-078`–`SRC-079` add derivatives foundations and OTC-documentation provenance; `SRC-080`–`SRC-082` cover ERC risk parity, HRP and liability-constrained allocation; `SRC-083`–`SRC-086` cover stochastic volatility, APT, EMH and currency exposure; `SRC-087` covers supervised learning; `SRC-088`–`SRC-091` cover goals/mental accounts, factor-risk-model provenance, copula methods and equity foundations; `SRC-092`–`SRC-093` cover tax-aware investing and risk-data/reporting governance. The audit now reports zero verified notes without source IDs; notes without adequate evidence were downgraded instead. Broader notes remain `unverified` when a source does not establish their full scope. The next tranche should prioritize high-importance concepts, local Iran evidence and investable data.

1. Add primary methodology sources for performance metrics and backtesting.
2. Add official methodology sources for risk metrics and derivatives where applicable.
3. Downgrade any claim whose source cannot be established to `unverified`.
4. Re-run validator and evidence report after every sourced research cycle.
