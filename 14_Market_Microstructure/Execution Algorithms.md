---
type: method
domain: market-microstructure
maturity: seed
importance: high
confidence: medium
created: 2026-08-23
updated: 2026-08-23
aliases: [Execution Algorithms]
tags: [microstructure, execution]
sources: [SRC-035]
related: [[Market Impact]], [[Transaction Costs]], [[Portfolio Rebalancing]], [[Order Book]], [[Adverse Selection]]
verification_status: unverified
---

# Execution Algorithms

قواعد اجرای order با trade-off میان price، urgency، participation، information leakage و impact؛ SRC-035 یک چارچوب execution-cost/impact عرضه می‌کند، اما VWAP/TWAP یا performance execution در venueهای دیگر را تضمین نمی‌کند. arrival price، slippage، fill، fees و market regime باید log شوند.
