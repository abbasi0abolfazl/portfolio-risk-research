---
type: paper
domain: asset-allocation
maturity: developing
importance: high
confidence: medium
created: 2026-08-23
updated: 2026-08-23
aliases: [Global Portfolio Optimization, Black-Litterman]
tags: [paper, Bayesian, allocation]
sources: [SRC-022]
related: [[Black-Litterman]], [[Portfolio Optimization]], [[Estimation Risk]], [[Asset Allocation]]
verification_status: verified
---

# Global Portfolio Optimization

## Citation

Black, Fischer and Robert Litterman (1992), *Financial Analysts Journal*, 48(5). [[Source Ledger]] SRC-022.

## Research question

چگونه می‌توان از خروجی‌های ناپایدار و «badly behaved» مدل‌های تخصیص جهانی فاصله گرفت، در حالی که دیدگاه‌های سرمایه‌گذار نیز وارد بهینه‌سازی شوند؟

## Method as described by publisher

از equilibrium جهانی CAPM برای expected excess returnهای neutral استفاده می‌شود؛ سپس viewهای نسبی یا مطلق سرمایه‌گذار با شدت متناسب با confidence برای tilt کردن weights وارد می‌شوند. اگر viewی وجود نداشته باشد، نقطهٔ neutral مبنای تصمیم است.

## Evidence scope

صفحهٔ ناشر مسئله و چارچوب مقاله را شرح می‌دهد، اما در منبع قابل‌دسترسی dataset تجربی، protocol backtest یا شواهد net-of-cost برای یک universe مشخص ارائه نشده است. بنابراین این note، روش‌شناسی مقاله را ثبت می‌کند، نه claim عملکرد تجربی.

## Access and extraction status

publisher summary بررسی شده، نه متن کامل مقاله. برای notation، construction دقیقِ covariance و uncertaintyِ viewها، یا مثال‌های مقاله باید نسخهٔ مجاز full text خوانده و extraction جداگانه ثبت شود؛ [[Full-text Access Register]] وضعیت را نگه می‌دارد.

## Why it matters

به مسئله حساسیت MVO به expected returns و ترکیب prior با views پاسخ می‌دهد؛ confidence و covariance views به model risk تبدیل می‌شوند.

## Limitations / research needs

equilibrium assumptions، view specification، parameter uncertainty، constraints، turnover و implementation costs باید در هر کاربرد مستقل ارزیابی شوند.
