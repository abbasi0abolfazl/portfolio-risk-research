---
type: tool
github: https://github.com/lballabio/QuantLib
language: C++ with Python, C#, Java and R bindings
license: BSD-3-Clause
stars: not_recorded_time_sensitive
activity: repository_observed_2026-08-23
domain: quantitative-finance
maturity: developing
importance: high
confidence: high
created: 2026-08-23
updated: 2026-08-23
aliases: [QuantLib Python]
tags: [tool, derivatives, pricing, risk, open-source]
sources: [SRC-107]
related: [[Options]], [[Futures]], [[Swaps]], [[Interest-Rate Risk]], [[Stochastic Volatility]], [[Monte Carlo]], [[Portfolio Risk Engine]], [[Experiment Runner]]
verification_status: verified
---

# QuantLib

## Purpose

QuantLib یک چارچوب open-source برای quantitative finance است که طبق مستندات رسمی برای modeling، trading و risk management طراحی شده و C++ را با bindingهای زبان‌های دیگر در دسترس قرار می‌دهد. این vault آن را candidate برای financial-engineering components می‌داند، نه یک engine تأییدشده برای محصول.

## Technical fit

برای pricing/curve/date-convention و model components مرتبط با [[Options]]، [[Swaps]]، risk factors و simulation می‌تواند مناسب باشد. انتخاب آن باید با coverage instrument، numerical behavior، performance، deployment language، observability و سازگاری با data model پروژه آزموده شود.

## License and commercial boundary

`SRC-107` modified BSD/3-Clause را اعلام می‌کند و استفاده در proprietary applications را مجاز می‌داند. پیش از embedding تجاری باید متن license release مشخص، binding مورد استفاده، dependency/SBOM، noticeها و jurisdictional model-validation بررسی شوند.

## Validation requirements

unit/integration tests، golden-price comparison، market-data convention checks، curve/calibration lineage، scenario reproducibility و independent model review لازم‌اند. وجود یک library به معنی صحت Greeks، valuation، risk report یا suitability hedging نیست.

## Decision status

`candidate`: تا زمانی که instrument scope، version pin، benchmark test و operational ownership ثبت نشده، به portfolio/risk product recommendation یا dependency production ارتقا نمی‌یابد.
