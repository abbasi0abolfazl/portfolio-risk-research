---
type: concept
domain: quantitative-finance
maturity: developing
importance: high
confidence: high
created: 2026-08-23
updated: 2026-08-23
aliases: [Estimation Risk, Parameter Uncertainty]
tags: [model-risk]
sources: [SRC-001, SRC-031]
related: [[Covariance Matrix]], [[Mean-Variance Optimization]], [[Robust Optimization]], [[Model Risk]]
verification_status: verified
---

# Estimation Risk

## تعریف

عدم‌قطعیت ناشی از برآورد پارامترهایی مانند μ، Σ، correlations و factor premia از نمونه محدود یا غیرایستا.

## چرا مهم است

بهینه‌ساز ممکن است به تفاوت‌های کوچک در ورودی‌ها وزن‌های بزرگ و ناپایدار بدهد. این یک پیوند مستقیم میان statistics و implementation است.

## پاسخ‌ها

[[Shrinkage Estimation]]، Bayesian priors، robust sets، constraints، resampling و allocationهای risk-based.

## محدودیت

هیچ روش واحدی uncertainty واقعی و regime change را حذف نمی‌کند؛ باید uncertainty به‌صورت سناریو و sensitivity گزارش شود.
