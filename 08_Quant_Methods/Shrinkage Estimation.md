---
type: method
domain: quantitative-finance
maturity: seed
importance: high
confidence: medium
created: 2026-08-23
updated: 2026-08-23
aliases: [Shrinkage Estimation]
tags: [statistics, covariance]
sources: [SRC-031]
related: [[Covariance Matrix]], [[Estimation Risk]], [[Mean-Variance Optimization]], [[Robust Optimization]]
verification_status: verified
---

# Shrinkage Estimation

## ایده

برآورد sample را به ساختار هدف کم‌نویزتر نزدیک می‌کند: `Σ̂ = αF + (1−α)S`، که S برآورد نمونه و F target structure است.

## کاربرد

می‌تواند ورودی پایدارتر برای [[Mean-Variance Optimization]] فراهم کند، اما انتخاب target و شدت shrinkage خود مسئله‌ای پژوهشی است.

## احتیاط

بهبود درون‌نمونه‌ای یا یک بازار خاص، شواهد عمومی برای همه regimes نیست. روش باید با walk-forward و baseline شفاف آزموده شود.
