---
type: concept
domain: quantitative-finance
subdomain: numerical methods
maturity: seed
importance: medium
confidence: low
created: 2026-08-23
updated: 2026-08-23
aliases: [Numerical Analysis]
tags: [numerical, computation]
sources: [SRC-053, SRC-055]
related: [[Monte Carlo]], [[Optimization]], [[Stochastic Control]], [[Portfolio Risk Engine]]
verification_status: verified
---

# Numerical Methods

## Role in the vault

روش‌های تقریبی برای مسائلی که closed-form عملی ندارند؛ مانند simulation، حل optimizer یا value-function approximation.

## Validation

precision، convergence، seed تصادفی، boundary cases و error tolerance باید در [[Experiment Runner]] ثبت شوند. دقت محاسباتی جای اعتبار داده یا validity اقتصادی را نمی‌گیرد.
