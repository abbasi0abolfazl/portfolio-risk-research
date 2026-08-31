---
type: product
domain: risk-technology
maturity: developing
importance: high
confidence: medium
created: 2026-08-23
updated: 2026-08-23
aliases: [Portfolio Risk Engine]
tags: [product, risk, API]
sources: [SRC-093]
related: [[Portfolio Analytics API]], [[Risk Models MOC]], [[Stress Testing]], [[Model Risk]], [[Automated Risk Monitoring]]
verification_status: unverified
---

# Portfolio Risk Engine

## Capability map

ingest positions/prices → normalize instruments → compute exposures/risk → scenario/stress → limits/alerts → reports/API. correctness، lineage، as-of time، model version، missing data و reproducibility باید product primitives باشند.

BCBS 239 اصول data aggregation و risk reporting را برای بانک‌ها صورت‌بندی می‌کند. این note آن‌ها را به‌عنوان design reference می‌گیرد، نه گواهی correctness، compliance یا product-market fit برای engine.

## Commercial boundary

engine محاسباتی به‌تنهایی product-market fit نیست؛ buyer، workflow، data rights، SLA، regulatory liability و integration باید validate شوند.
