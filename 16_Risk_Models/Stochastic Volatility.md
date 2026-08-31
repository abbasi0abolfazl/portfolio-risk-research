---
type: model
domain: risk-models
maturity: seed
importance: high
confidence: medium
created: 2026-08-23
updated: 2026-08-23
aliases: [Stochastic Volatility]
tags: [risk-models, volatility]
sources: [SRC-083]
related: [[Volatility]], [[GARCH]], [[Options]], [[Monte Carlo]], [[Model Risk]]
verification_status: verified
---

# Stochastic Volatility

مدل‌سازی volatility به‌عنوان process نه صرفاً تابع deterministic گذشته. latent-state inference، calibration، option surface، jumps و parameter uncertainty منابع model risk هستند.

مدل Heston نمونه‌ای از stochastic volatility است که برای option pricing با correlation میان variance و قیمت دارایی ساخته شده است. انتخاب این یا هر specification دیگر باید با calibration و validation جداگانه توجیه شود.
