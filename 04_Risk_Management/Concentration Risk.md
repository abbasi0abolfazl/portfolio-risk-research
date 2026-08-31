---
type: concept
domain: risk-management
subdomain: market-risk
maturity: developing
importance: high
confidence: medium
created: 2026-08-23
updated: 2026-08-23
aliases: [Concentration Risk, Portfolio Concentration]
tags: [risk, portfolio, diversification, exposures]
sources: [SRC-001, SRC-123]
related: [[Diversification]], [[Portfolio Constraints]], [[Factor Risk Model]], [[Liquidity Risk]], [[Fire Sales]], [[Stress Testing]], [[Active Share]]
verification_status: unverified
---

# Concentration Risk

## Definition

ریسک حساسیت نامتناسبِ پرتفوی به یک issuer، industry، factor، کشور، currency، counterparty، دارایی کم‌نقدشونده یا کانالِ مشترک دیگر. تعداد زیاد position لزوماً تمرکز کم را تضمین نمی‌کند؛ exposureهای هم‌بسته یا مالکیت مشترک می‌توانند ریسک را حفظ کنند.

## Why it matters

تمرکز می‌تواند [[Diversification]] را تضعیف و اثر یک shock را بر P&L، نقدشوندگی و حدهای ریسک بزرگ کند. در فشارهای بازار، concentration در دارایی‌های کم‌نقدشونده یا funding مشترک می‌تواند با [[Fire Sales]] و [[Liquidity Risk]] هم‌افزا شود.

## Evidence and tension

SRC-123 رابطهٔ تمرکز صنعتی و عملکرد صندوق‌های سهامی فعال آمریکا را در ۱۹۸۴–۱۹۹۹ بررسی کرده و پس از کنترل‌های risk/style، عملکرد متوسط بالاتری را برای صندوق‌های متمرکزتر گزارش می‌کند. نویسندگان این یافته را با امکان مزیت اطلاعاتی managerها سازگار می‌دانند. این evidence فقط همان sample، تعریف تمرکز صنعتی و روش‌های سنجش مقاله را پوشش می‌دهد؛ از آن نمی‌توان نتیجه گرفت تمرکز برای هر سرمایه‌گذار، market، factor، دوره یا پس از هزینه‌ها مطلوب است.

## Measurement map

اندازه‌گیری باید با نوع exposure هم‌راستا باشد، نه صرفاً weight اسمی:

1. وزن و contribution به risk برای issuer/sector/country/currency.
2. exposure مبتنی بر factor و هم‌بستگیِ holdings؛ [[Factor Risk Model]] می‌تواند بخشی از این دید را مدل کند.
3. concentration در liquidity، counterparty و maturity.
4. سناریوی shock و sensitivity به بزرگ‌ترین exposureها.

انتخاب metric، threshold و aggregation به mandate، benchmark، liquidity و هدف پرتفوی وابسته است.

## Portfolio controls

[[Portfolio Constraints]]، بودجه‌بندی ریسک، diversification و stress scenario ابزارهای بالقوه‌اند. کنترل باید trade-off میان conviction/active management، هزینهٔ اجرا، ظرفیت، tax و tracking error را شفاف کند؛ limit یکسان برای همهٔ mandateها معتبر نیست.

## Open question

چه سطحی از تمرکز، پس از هزینه و با کنترل factor/liquidity، برای universe و benchmark مشخص قابل‌دفاع است؟ این پرسش به protocol و دادهٔ قابل‌سرمایه‌گذاری نیاز دارد.

## Source boundary

SRC-001 مبنای نظری diversification را فراهم می‌کند و SRC-123 evidence تجربیِ محدودِ تمرکز صنعتی در صندوق‌های فعال آمریکاست. هیچ‌یک حد تمرکز، نتیجهٔ عملکرد یا سیاست اجراییِ جهان‌شمول تعیین نمی‌کند.
