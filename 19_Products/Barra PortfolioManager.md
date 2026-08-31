---
type: product
domain: products
maturity: seed
importance: high
confidence: medium
created: 2026-08-23
updated: 2026-08-23
aliases: [Barra PortfolioManager]
tags: [product, factor-models, attribution]
sources: [SRC-005]
related: [[MSCI]], [[Factor Investing MOC]], [[Portfolio Optimization MOC]]
verification_status: verified
---

# Barra PortfolioManager

## Problem and customer

MSCI این محصول را platform ابری برای سرمایه‌گذاران حرفه‌ایِ سهام معرفی می‌کند که construct، analyze و optimize کردن پرتفوی را در یک workflow می‌خواهند. تعداد مشتری، میزان adoption و pain point واقعی آنان در source عمومی سنجیده نشده است.

## Publicly described capabilities

قابلیت‌های توصیف‌شده شامل risk/return attribution با چارچوب‌های Brinson، factor-based و hybrid؛ scenario/what-if؛ portfolio construction، optimization و backtest؛ peer analytics؛ بارگذاری holdings/asset data؛ factor/alpha/attribute اختصاصی و reporting خودکار است.

## Architecture inference

معماری قابل‌استنباط از صفحه: `holdings and market/third-party data → factor and attribution models → optimizer/scenario/backtest → analyst workflow → export/reporting`. این inference، architecture داخلی، data lineage یا reproducibility دقیق را اثبات نمی‌کند.

## Limitations

این توصیف از منبع رسمی است و به‌تنهایی evidence عملکرد، model accuracy، data licence، value-for-money یا suitability نیست. فرمول/دامنهٔ واقعی modelها و نتایج هر portfolio نیازمند methodology و validation جداگانه‌اند.

## Commercial relevance

وجود workflowهای attribution، scenario و data loading نشان می‌دهد یک API صرفاً محاسباتی با workflow نهادی تفاوت دارد. اینکه کدام لایه در بازار یا ایران underserved است، همچنان سؤال باز [[Question 10 - Analytics API Demand]] است.

## Sources

`SRC-005` در [[Source Ledger]]. برای comparison محدود capability به [[Institutional Portfolio Platform Capability Map]] مراجعه کنید.
