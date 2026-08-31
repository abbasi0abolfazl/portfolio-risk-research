---
type: concept
domain: factor-investing
maturity: developing
importance: medium
confidence: medium
created: 2026-08-23
updated: 2026-08-23
aliases: [Low Volatility Factor, Low Vol]
tags: [factor, volatility]
sources: [SRC-117]
related: [[Factor Investing MOC]], [[Market Risk]], [[Risk Parity]], [[Factor Crowding]]
verification_status: verified
---

# Low Volatility Factor

## Definition

Low Volatility یک family از constructionهاست که دارایی‌ها را بر اساس historical یا forecast volatility پایین‌تر rank/weight می‌کند. selection rule، estimation window، frequency، weighting، sector/country constraints و treatment covariance باید صریح باشند؛ «low volatility» نام یک exposure است، نه یک portfolio واحد.

## Evidence scope

Blitz و van Vliet در `SRC-117` decileهایی بر پایهٔ historical volatility را در نمونهٔ جهانی و بازارهای آمریکا/اروپا/ژاپن در 1986–2006 بررسی می‌کنند و از بازده risk-adjusted بالاترِ low-volatility در sample خود گزارش می‌دهند. این نتیجه به definition volatility، universe، breakpoint، weighting، data و دورهٔ آنان محدود است؛ آن را نباید به premium همیشگی، alpha خالص یا علت روان‌شناختیِ اثبات‌شده تبدیل کرد.

## Distinctions

- [[Defensive Factor]] و BAB بر beta، leverage/funding constraints و construction متفاوتی تمرکز دارند؛ هم‌پوشانی مفهومی با low-volatility به معنی یکسانی exposure نیست.
- [[Minimum Variance]] مسئلهٔ بهینه‌سازی covariance-based برای کل portfolio است؛ ranking تک‌سهمی بر volatility فقط از بخشی از information استفاده می‌کند.
- volatility پایین می‌تواند با sector، duration، quality، valuation یا liquidity exposureها هم‌بسته باشد؛ attribution باید این موارد را جدا کند.

## Implementation and risk

برآورد volatility به regime، missing data و frequency حساس است. rebalancing می‌تواند turnover/cost ایجاد کند و crowding یا concentration در segmentهای دفاعی، drawdown و liquidity risk را تغییر دهد. هر backtest باید benchmark، corporate actions، capacity، taxes و implementation shortfall را ثبت کند.

## Open questions

- آیا exposure پس از هزینه و constraintهای universe هدف باقی می‌ماند؟
- سهم beta، sector و quality در return attribution چیست؟
- در regimeهای نرخ/تورم/بحران، correlation و drawdown آن با portfolio چگونه تغییر می‌کند؟

## Sources

`SRC-117` در [[Source Ledger]]؛ یک مطالعهٔ تاریخی است، نه تضمین عملکرد یا توصیهٔ factor allocation.
