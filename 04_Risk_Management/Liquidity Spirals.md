---
type: concept
domain: risk-management
subdomain: liquidity-risk
maturity: developing
importance: high
confidence: high
created: 2026-08-23
updated: 2026-08-23
aliases: [Liquidity Spiral, Funding-Market Liquidity Feedback]
tags: [risk, liquidity, funding, systemic-risk]
sources: [SRC-121]
related: [[Liquidity Risk]], [[Market Liquidity]], [[Funding Liquidity]], [[Margin]], [[Collateral]], [[Leverage]], [[Systemic Risk]], [[Stress Testing]], [[Liquidity Crisis Scenario]]
verification_status: verified
---

# Liquidity Spirals

## Definition

چرخهٔ بازخوردی‌ای که در آن افت [[Funding Liquidity]] توان معامله‌گران برای تأمین نقدشوندگی بازار را محدود می‌کند، افت [[Market Liquidity]] به ارزش وثیقه و شرایط تأمین مالی فشار می‌آورد، و این فشارِ دوم، افت اولیه را تشدید می‌کند.

## Model evidence

SRC-121 در یک مدل، نقدشوندگی بازار را به سهولت معامله و نقدشوندگی تأمین مالی را به توان دسترسی معامله‌گران به funding پیوند می‌دهد. در شرایط مشخص مدل، margin می‌تواند ناپایدارکننده باشد و دو نوع نقدشوندگی به‌صورت متقابل چرخهٔ تقویتی بسازند. مقاله همچنین پیش‌بینی‌های آزمون‌پذیر دربارهٔ خشک‌شدن ناگهانی نقدشوندگی، commonality میان اوراق، ارتباط با volatility، flight to quality و هم‌حرکتی با بازار مطرح می‌کند.

## Portfolio and risk application

- در stress test، فروضِ ثابت برای spread، market impact، haircut یا امکان تمدید funding می‌تواند کافی نباشد.
- [[Leverage]]، [[Margin]]، collateral quality و concentration در counterparties باید همراه با liquidation horizon بررسی شوند.
- response عملی می‌تواند شامل limit برای leverage/liquidity، cash buffer، سناریوی margin call و محدودیت فروش اجباری باشد؛ انتخاب calibration و limit به پرتفوی، قراردادها و بازار واقعی وابسته است.

## Limitations

این یک چارچوب نظری است، نه برآورد احتمال بحران یا اثبات وقوع spiral در هر بازار. وجود، شدت و زمان‌بندی بازخورد به ساختار تأمین مالی، قراردادها، کیفیت وثیقه، بازیگران و شرایط نهادی همان بازار وابسته است. این یادداشت هیچ ادعایی دربارهٔ یک بازار ایران، دارایی یا پرتفوی مشخص ندارد.

## Related concepts

[[Liquidity Risk]] → [[Funding Liquidity]] / [[Market Liquidity]] → [[Margin]] و [[Collateral]] → [[Leverage]] → [[Systemic Risk]] → [[Stress Testing]]

## Source boundary

SRC-121 برای تعریف رابطهٔ model-based و پیش‌بینی‌های خود مقاله استفاده شده است؛ برای calibration، دادهٔ بازار، یا نتیجه‌گیری سرمایه‌گذاری باید داده و protocol مستقلِ قابل‌ممیزی اضافه شود.
