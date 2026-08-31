---
type: method
domain: portfolio-management
maturity: seed
importance: medium
confidence: medium
created: 2026-08-23
updated: 2026-08-23
aliases: [Kelly Criterion]
tags: [portfolio, sizing]
sources: [SRC-103]
related: [[Expected Utility Theory]], [[Portfolio Optimization]], [[Estimation Risk]], [[Risk Management MOC]]
verification_status: unverified
---

# Kelly Criterion

## Definition

قاعدهٔ sizing برای بیشینه‌کردن expected log wealth تحت distribution، odds و probabilityهای مشخص. `SRC-103` مسئلهٔ betting با odds منصفانه و arbitrary را به بیشینه‌سازی نرخ رشد نمایی سرمایه وصل می‌کند؛ صورت‌بندی اصلی، prediction یا portfolio rule آماده برای بازار نیست.

## Assumptions and formulation boundary

در کاربرد مالی، inputهای احتمال/بازده، استقلال یا dynamics، امکان leverage، horizon، tax و هزینه، و bankruptcy boundary باید صریح شوند. با خطای کوچک در expected return/probability، fraction پیشنهادی می‌تواند بسیار ناپایدار شود؛ از این‌رو `fractional Kelly` یک انتخاب governance/risk appetite است، نه نتیجهٔ خودکار مقالهٔ اصلی.

## Portfolio and risk application

Kelly می‌تواند برای sizing در کنار [[Portfolio Constraints]]، drawdown limit و stress test مطرح شود، اما جایگزین [[Estimation Risk]]، liquidity یا suitability نیست. full-Kelly ممکن است path risk و drawdown غیرقابل‌قبول بسازد، حتی اگر objective بلندمدتِ مدل را بیشینه کند.

## Evidence boundary

`SRC-103` ارتباط log-growth و information rate را در مسئلهٔ خود نشان می‌دهد. هیچ backtest، calibration بازار، هزینهٔ معامله یا شواهدی برای برتری Kelly در portfolioهای واقعی از این source نتیجه نمی‌شود.
