---
type: method
domain: asset-allocation
maturity: seed
importance: high
confidence: low
created: 2026-08-23
updated: 2026-08-23
aliases: [Hierarchical Risk Parity, HRP]
tags: [allocation, clustering]
sources: [SRC-081]
related: [[Risk Parity]], [[Covariance Matrix]], [[Estimation Risk]], [[Mean-Variance Optimization]]
verification_status: unverified
---

# HRP

## ایده

با استفاده از ساختار hierarchical/clustering و allocation بازگشتی، وابستگی مستقیم به inverse covariance در MVO را کاهش می‌دهد.

مقالهٔ López de Prado، HRP را با clustering و recursive bisection معرفی می‌کند و تصریح می‌کند که الگوریتم به inverse covariance نیاز ندارد. نتیجهٔ خارج‌نمونهٔ مقاله یک claim وابسته به protocol است، نه حکم کلی.

## پژوهش لازم

انتخاب distance، linkage، window، rebalance و هزینه معاملات می‌تواند نتیجه را تغییر دهد. → [[Question 02 - HRP Robustness]]
