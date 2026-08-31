---
type: method
domain: optimization
maturity: developing
importance: high
confidence: high
created: 2026-08-23
updated: 2026-08-23
aliases: [MVO, Mean Variance Optimization]
tags: [optimization]
sources: [SRC-001]
related: [[Modern Portfolio Theory]], [[Covariance Matrix]], [[Shrinkage Estimation]], [[Robust Optimization]], [[Transaction Costs]]
verification_status: verified
---

# Mean-Variance Optimization

## تعریف

حل مسئله انتخاب وزن‌ها برای کمینه‌کردن variance در سطح بازده هدف، یا بیشینه‌کردن utility بازده و ریسک.

## مسئله نمونه

`min_w 1/2 wᵀΣw - λwᵀμ` subject to budget، bounds، leverage و turnover constraints.

## زنجیره خطا

`Covariance Matrix → Estimation Risk → Unstable weights → Turnover / concentration`.

راهکارها شامل [[Shrinkage Estimation]]، constraints، resampling و [[Robust Optimization]] هستند.

## ارزیابی

باید out-of-sample، walk-forward، هزینه معاملات، turnover، liquidity و drawdown گزارش شود؛ backtest درون‌نمونه‌ای کافی نیست.

