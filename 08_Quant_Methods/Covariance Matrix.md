---
type: concept
domain: quantitative-finance
maturity: developing
importance: high
confidence: high
created: 2026-08-23
updated: 2026-08-23
aliases: [Covariance Matrix, Σ]
tags: [statistics, risk]
sources: [SRC-001, SRC-031]
related: [[Mean-Variance Optimization]], [[Estimation Risk]], [[Shrinkage Estimation]], [[Factor Risk Model]], [[Correlation Breakdown]]
verification_status: verified
---

# Covariance Matrix

## تعریف

ماتریسی که covariance بین بازده دارایی‌ها را نگه می‌دارد و در محاسبه ریسک پرتفوی به‌کار می‌رود.

## کاربرد

`σ²_p = wᵀΣw`. بنابراین diversification به covarianceهای متقابل وابسته است، نه فقط تعداد دارایی‌ها.

## ریسک برآورد

نمونه‌های کوتاه، داده‌های پرت، non-stationarity و تغییر رژیم می‌توانند Σ را ناپایدار کنند. [[Shrinkage Estimation]] و [[Factor Risk Model]] راهکارهای کاهش بعد/نویز هستند.

## پرسش باز

آیا برآورد covariance در افق و regime مورد استفاده، به‌طور out-of-sample پایدار می‌ماند؟ → [[Question 01 - Covariance Stability]]
