---
type: product
domain: products
maturity: developing
importance: high
confidence: medium
created: 2026-08-23
updated: 2026-08-23
aliases: [Aladdin Risk]
tags: [product, risk, institutional]
sources: [SRC-004]
related: [[BlackRock]], [[Risk Management MOC]], [[Portfolio Analytics API]], [[Scenario Analysis Platform]]
verification_status: verified
---

# Aladdin Risk

## Problem and customer

برای تیم‌های سرمایه‌گذاری/ریسک نهادی که به نمای یکپارچه از portfolio risk و return در asset classها نیاز دارند. صفحهٔ عرضه‌کننده مخاطبان نهادی متعددی را فهرست می‌کند، اما مسئله، میزان استفاده و ارزش دریافت‌شده نزد هر مشتری به‌طور مستقل سنجیده نشده است.

## Publicly described capabilities

BlackRock framework مشترک position/data/analytics، modelهای multi-asset، factor/security/sector exposure، scenario/stress، portfolio construction، performance attribution، governance/exception monitoring و Aladdin Studio/API را در صفحه رسمی ذکر می‌کند.

## Product architecture inference

از متن رسمی می‌توان به‌صورت inference زنجیره `data framework → risk models → scenario/optimization → governance/workflow → API/extensibility` را استخراج کرد؛ جزئیات داخلی معماری، داده‌های مشتری، روش calibration و کنترل‌های عملیاتی عمومی نیست.

## Constraints and disclosure

خود عرضه‌کننده تصریح می‌کند که محاسبات risk/performance به assumptions، historical correlations و input کاربران وابسته‌اند و نتیجهٔ آینده را تضمین نمی‌کنند. همچنین قابلیت‌ها ممکن است در هر jurisdiction عرضه نشوند. بنابراین این یادداشت نه recommendation است و نه مبنای بررسی regulatory برای ایران.

## Commercial relevance

فرصت کوچک‌تر می‌تواند روی یک workflow باریک، داده محلی یا integration کم‌هزینه تمرکز کند؛ این فقط hypothesis است.

## Connections

برای مقایسهٔ لایه‌های عمومیِ capability با [[Barra PortfolioManager]]، [[Bloomberg PORT]] و [[FactSet Portfolio Analytics]]، [[Institutional Portfolio Platform Capability Map]] را ببینید. مقایسه price، implementation effort، accuracy یا market gap خارج از evidence فعلی است.

## Sources

`SRC-004` یک صفحهٔ رسمیِ عرضه‌کننده است؛ قابلیت‌های توصیف‌شده را پشتیبانی می‌کند، نه performance، pricing یا suitability مستقل.
