---
type: metric
domain: performance
maturity: developing
importance: medium
confidence: high
created: 2026-08-23
updated: 2026-08-23
aliases: [Treynor Ratio, Treynor Measure]
tags: [performance, capm, systematic-risk]
sources: [SRC-124]
related: [[Portfolio Performance]], [[Beta]], [[CAPM]], [[Sharpe Ratio]], [[Benchmarking]]
verification_status: verified
---

# Treynor Ratio

## Definition

بازده مازاد پرتفوی نسبت به نرخ بدون‌ریسک، تقسیم بر [[Beta]] آن در یک افق و convention مشخص. این سنجه، در چارچوبی نزدیک به [[CAPM]]، بازده را نسبت به ریسک systematic می‌سنجد، نه نوسان کل.

## When it is informative

برای مقایسهٔ portfolioهای به‌قدر کافی متنوع، beta و market proxy قابل‌دفاع، و exposureهای قابل‌اندازه‌گیری مناسب‌تر است. با [[Sharpe Ratio]] تفاوت دارد: Sharpe از total volatility استفاده می‌کند، درحالی‌که Treynor به beta متکی است.

## Limitations

اگر پرتفوی متمرکز، دارای tail risk، exposure غیرخطی یا beta ناپایدار باشد، اتکا به Treynor می‌تواند گمراه‌کننده باشد. نرخ بدون‌ریسک، market proxy، دوره، هزینه، leverage و روش برآورد beta باید گزارش شوند. نسبت بالا، skill پایدار یا suitability را ثابت نمی‌کند.

## Source boundary

SRC-124 مقالهٔ اصلی Treynor برای rating مدیریت صندوق‌های investment است. کاربرد آن در هر پرتفوی به مفروضات و کیفیت برآورد beta وابسته است.
