---
type: tool
domain: performance
maturity: developing
importance: high
confidence: high
created: 2026-08-31
updated: 2026-08-31
aliases: [pyfolio, pyfolio package]
tags: [tool, python, performance, tearsheet, risk-attribution, drawdowns]
sources: [SRC-034, SRC-158]
related: [[Performance MOC]], [[Sharpe Ratio]], [[Sortino Ratio]], [[Calmar Ratio]], [[Drawdown]], [[Active Share]]
verification_status: verified
---

# pyfolio (Python Library)

## معرفی

‏`pyfolio` یک کتابخانه پایتون توسعه‌یافته توسط شرکت کوانتوپیان (Quantopian) برای تحلیل عملکرد، ارزیابی پروفایل ریسک و تولید گزارش‌های جامع تصویری (Tearsheets) برای استراتژی‌های سرمایه‌گذاری الگوریتمی و پورتفوها است. [[Source Ledger]] SRC-158.

## مؤلفه‌ها و گزارش‌های عملکردی

- **برگه تحلیلی بازده (Returns Tearsheet)**: محاسبه بازده تجمعی، نوسان سالانه، نرخ رشد سالانه مرکب (CAGR)، نسبت شارپ ([[Sharpe Ratio]])، نسبت سورتینو ([[Sortino Ratio]]) و نسبت کالمار ([[Calmar Ratio]]).
- **تحلیل دراودان‌ها (Drawdowns Analysis)**: شناسایی ۵ افت شدید تاریخی ([[Drawdown]]) به همراه تاریخ شروع، عمق افت، تاریخ پایان و زمان ریکاوری.
- **انتساب مواجهه و ظرفیت (Holdings & Capacity)**: تحلیل گردش معاملاتی ([[Turnover]])، لغزش قیمتی، اهرم موثر و آزمون مواجهه با عوامل ریسک مشترک (Fama-French Factors).
- **ارزیابی رویدادهای بحرانی (Event Risk)**: تحلیل استرس مقایسه‌ای عملکرد پورتفو در رویدادهای تاریخی مانند حباب دات‌کام، بحران مالی ۲۰۰۸، و بحران بدهی اروپا.

## پیوند با آزمایش‌ها

در ارزیابی نتایج بک‌تست‌ها و آزمایش‌های تخصیص دارایی در [[Experiment 001 - Allocation Robustness]] کاربرد دارد.
