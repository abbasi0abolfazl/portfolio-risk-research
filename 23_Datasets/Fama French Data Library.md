---
type: dataset
domain: datasets
maturity: seed
importance: high
confidence: high
created: 2026-08-23
updated: 2026-08-23
aliases: [Kenneth French Data Library, Fama-French Data]
tags: [dataset, factors]
sources: [SRC-011]
related: [[Factor Investing MOC]], [[Factor Risk Model]], [[Question 02 - HRP Robustness]]
verification_status: verified
---

# Fama French Data Library

## Provider and coverage

کتابخانه رسمی Kenneth R. French در صفحه بررسی‌شده، seriesهای روزانه/ماهانه و regional factor portfolios از جمله 3-factor و 5-factor را فهرست می‌کند.

## Potential experiments

factor exposure، replication/teaching، sensitivity of allocation to factor proxies.

## Recorded research snapshot

Experiment 001 در 2026-08-23، snapshotهای `10 Industry Portfolios` و `30 Industry Portfolios` روزانه را برای بازهٔ 2016 تا 2025 به indexهای تجمعی پژوهشی تبدیل کرد. metadata هر universe در `22_Experiments/data/` URL، checksum، تعریف portfolio، تاریخ دسترسی و transformation را نگه می‌دارد. این proxyهای value-weighted دادهٔ investable یا مجوز محصولی نیستند.

## Caveats

پوشش و تعریف هر فایل باید در metadata همان فایل بررسی شود؛ وجود یک فایل در library به‌معنی license تجاری یا قابل‌استفاده بودن برای همه محصولات نیست. تاریخ دریافت و checksum باید در experiment ثبت شود.

پیش از اتصال این داده به product/commercial workflow، `validate_dataset_manifests.py . --require-commercial` باید pass شود؛ manifestهای proxy فعلی عمداً آن شرط را ندارند.
