---
type: metric
domain: performance
maturity: developing
importance: medium
confidence: high
created: 2026-08-23
updated: 2026-08-23
aliases: [M2, M², Modigliani Risk-Adjusted Performance, RAP]
tags: [performance, risk-adjusted-return, benchmark]
sources: [SRC-126]
related: [[Portfolio Performance]], [[Sharpe Ratio]], [[Benchmarking]], [[Volatility]], [[Leverage]]
verification_status: verified
---

# Modigliani–Modigliani Measure

## Definition

M² یا RAP بازدهِ تعدیل‌شده با ریسک را به واحد «بازده» بیان می‌کند: بازده پرتفوی پس از مقیاس‌کردن نوسان آن به سطح نوسان benchmark (با فرض borrowing/lending در نرخ بدون‌ریسک)، و معمولاً مقایسه با بازده benchmark. از نظر شهودی، تبدیلِ قابل‌توضیح‌تری از [[Sharpe Ratio]] برای مخاطبی است که با درصد بازده کار می‌کند.

## Interpretation

برای مقایسه باید benchmark، نرخ بدون‌ریسک، افق، convention بازده و روش annualization یکسان باشد. تفاوت M² به‌تنهایی علت عملکرد، skill یا امکان اجرای leverage را نشان نمی‌دهد.

## Limitations

مقیاس‌کردن نوسان می‌تواند هزینهٔ financing، margin، liquidity، محدودیت leverage، non-normality و tail risk را پنهان کند. بنابراین نتیجه برای strategyهای illiquid یا غیرخطی باید کنار [[Stress Testing]] و سنجه‌های downside تفسیر شود.

## Source boundary

SRC-126 مقالهٔ اصلی Modigliani–Modigliani را برای تعریف سنجه ثبت می‌کند؛ این note نه امکان borrowing/lending واقعی و نه برتری یک strategy را تأیید نمی‌کند.
