---
type: method
domain: optimization
maturity: seed
importance: high
confidence: medium
created: 2026-08-23
updated: 2026-08-23
aliases: [Robust Optimization]
tags: [optimization, uncertainty]
sources: [SRC-038]
related: [[Portfolio Optimization]], [[Distributionally Robust Optimization]], [[Estimation Risk]], [[Shrinkage Estimation]], [[Model Risk]]
verification_status: verified
---

# Robust Optimization

## ایده

به‌جای یک برآورد نقطه‌ای، uncertainty set برای parameters یا scenarioها در نظر می‌گیرد و راه‌حلی می‌سازد که تحت بدترین/طیفی از حالات قابل‌قبول resilientتر باشد. برای uncertainty در distribution بازده، به [[Distributionally Robust Optimization]] مراجعه شود.

## trade-off

robustness می‌تواند به محافظه‌کاری، turnover کمتر یا utility کمتر در حالت درست منجر شود؛ اندازه uncertainty set و معیار worst-case باید با داده و decision context توجیه شود.
