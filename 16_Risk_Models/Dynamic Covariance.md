---
type: model
domain: risk-models
maturity: seed
importance: high
confidence: low
created: 2026-08-23
updated: 2026-08-23
aliases: [Dynamic Covariance]
tags: [risk-models, covariance]
sources: [SRC-071]
related: [[Risk Models MOC]], [[Covariance Matrix]], [[GARCH]], [[Stochastic Volatility]], [[Stress Testing]]
verification_status: verified
---

# Dynamic Covariance

کوواریانس پویا اجازه می‌دهد وابستگی و volatility در زمان تغییر کنند؛ DCCِ Engle یک کلاس مشخص از مدل‌های GARCH چندمتغیره برای correlation زمان‌متغیر است. estimation window، regularization، missing data و regime shift می‌توانند خروجی را ناپایدار کنند. استفاده عملی باید با backtest، stress test و کنترل model risk همراه باشد.
