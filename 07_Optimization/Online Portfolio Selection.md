---
type: method
domain: optimization
subdomain: sequential-decision
maturity: developing
importance: medium
confidence: high
created: 2026-08-23
updated: 2026-08-23
aliases: [Online Portfolio Selection, Universal Portfolios, Sequential Portfolio Selection]
tags: [optimization, online-learning, portfolio, rebalancing]
sources: [SRC-129]
related: [[Portfolio Optimization]], [[Portfolio Rebalancing]], [[Kelly Criterion]], [[Backtesting]], [[Transaction Costs]], [[Portfolio Constraints]], [[Model Risk]]
verification_status: verified
---

# Online Portfolio Selection

## Definition

روش‌های online portfolio selection weights را به‌صورت sequential و بدون دانستن بازده آینده به‌روزرسانی می‌کنند. معیار مقایسه باید از پیش مشخص شود؛ در Universal Portfolioِ Cover، benchmark اصلی بهترین constant-rebalanced portfolio است که فقط پس از مشاهدهٔ کل مسیر بازده معلوم می‌شود.

## Methodological evidence

SRC-129 الگوریتمی معرفی می‌کند که برای دنباله‌های bounded از relative returns و تحت شرایط مقاله، به همان نرخ رشد نماییِ benchmarkِ hindsight نزدیک می‌شود. این guarantee asymptotic و نسبت‌به benchmark مشخص است؛ به معنی پیش‌بینی بازده، شکست‌دادن هر strategy، یا سود خالص پس از هزینه نیست.

## Implementation map

1. تعریف universe، دادهٔ price/return و convention corporate actions.
2. تعیین portfolio domain و [[Portfolio Constraints]] مانند long-only، حد وزن و نقدشوندگی.
3. مشخص‌کردن cadence بازتخصیص و مدل [[Transaction Costs]].
4. اجرای walk-forward [[Backtesting]]، بدون leakage و با benchmarkهای هم‌هزینه.
5. تحلیل turnover، capacity، drawdown و حساسیت به universe/window.

## Relation to other methods

[[Kelly Criterion]] یک objective رشد لگاریتمی با probability/odds یا مدل بازده مشخص دارد؛ universal portfolio به‌دنبال رقابت online با constant-rebalanced portfolios در hindsight است. هر دو ممکن است turnover و exposureهای دشوارِ اجرایی تولید کنند و جایگزین risk governance نیستند.

## Limitations

Guaranteeهای نظری ممکن است در finite sample، universe بزرگ، دادهٔ ناسازگار، transaction cost، tax، market impact، borrowing constraint یا تغییر رژیم ارزش عملی کمی داشته باشند. انتخاب universe و benchmark، data-snooping و implementation assumptions منابع [[Model Risk]] هستند.

## Source boundary

SRC-129 برای construction و guarantee asymptotic Universal Portfolios استفاده شده است. هیچ backtest، هزینه، ظرفیت یا performance claim برای این vault ثبت نشده است.
