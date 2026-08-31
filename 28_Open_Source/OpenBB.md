---
type: tool
domain: quantitative-finance
maturity: developing
importance: medium
confidence: high
created: 2026-08-31
updated: 2026-08-31
aliases: [OpenBB, OpenBB Terminal, OpenBB Platform]
tags: [open-source, financial-data, investment-platform, python]
sources: [SRC-132]
related: [[Bloomberg PORT]], [[FactSet Portfolio Analytics]], [[Quantitative Finance MOC]], [[Datasets MOC]]
verification_status: verified
---

# OpenBB

## معرفی

‏OpenBB یک اکوسیستم تحقیقات سرمایه‌گذاری منبع‌باز است که به عنوان جایگزین مدرن و ماژولار برای ترمینال‌های سنتی مالی طراحی شده است. هسته اصلی آن شامل پلتفرم OpenBB Platform و SDK پایتون است که امکان اتصال استاندارد به ده‌ها ارائه‌دهنده داده مالی، اقتصاد کلان، ارز دیجیتال و اوراق بهادار را فراهم می‌سازد.

## مؤلفه‌ها و کاربردها

- لایه اتصال داده (Data Provider Integration): دسترسی یکپارچه به ارائه‌دهندگان داده رایگان و تجاری از جمله FRED، FMP، Alpha Vantage، Polygon و CBOE.
- ماژول‌های تحلیل تکنیکال و فاندامنتال: ابزارهای ارزیابی صورت‌های مالی، برآورد مدل‌های کمی، تحلیل اقتصاد کلان و مشتقات.
- پلتفرم توسعه‌پذیر (Extensible Architecture): امکان اتصال خطوط لوله سفارشی داده برای بازارهای محلی یا داده‌های درون‌سازمانی.

## محدودیت‌ها

- داده‌های ارائه‌دهندگان رایگان ممکن است فاقد تعدیلات دقیق شرکتی (Corporate Actions) یا دارای تأخیر زمانی باشند.
- تحلیل‌های پیشرفته پورتفوی سازمانی نیازمند اعتبارسنجی مستقل ماتریس کواریانس و مدل‌های ریسک است.
