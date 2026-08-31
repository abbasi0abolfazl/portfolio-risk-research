---
type: research-question
domain: asset-allocation
maturity: seed
importance: high
confidence: low
created: 2026-08-23
updated: 2026-08-23
aliases: [HRP Robustness]
tags: [question, allocation]
sources: [SRC-080, SRC-081, SRC-032, SRC-035]
related: [[HRP]], [[Risk Parity]], [[Transaction Costs]], [[Mean-Variance Optimization]]
verification_status: unverified
---

# Question 02 - HRP Robustness

آیا نتایج HRP در برابر انتخاب distance، linkage، window، universe و rebalance پایدار است و آیا مزیت ادعایی پس از cost باقی می‌ماند؟

## Hypothesis

HRP فقط در صورتی candidate robust است که ranking risk/cost آن در pre-registered sensitivity grid به یک انتخاب دلخواه clustering وابسته نباشد.

## Data and method

walk-forward long-only با universeهای ثبت‌شده؛ grid شامل distance، linkage، window، rebalance و cost و baselineهای MVO/Risk Parity.

## Evidence base and boundary

`SRC-081` HRP و آزمون‌های نویسنده را ارائه می‌کند؛ `SRC-080` مبنای ERC/risk parity است؛ `SRC-032` discipline ارزیابی خارج‌نمونه را پشتیبانی می‌کند و `SRC-035` ضرورت واردکردن execution cost را. این منابع، protocol این پرسش را توجیه می‌کنند ولی ranking یا برتری HRP را برای proxyهای فعلی یا بازار دیگر اثبات نمی‌کنند.

## Output and decision

artifactهای config/hash و جدول realized risk، drawdown، turnover و cost؛ نتیجه فقط برای universe/license ثبت‌شده گزارش می‌شود.

اولین نتیجهٔ exploratory در [[Experiment 001 - Proxy Sensitivity Observation]] ثبت شده است: sensitivity مشاهده شد، اما هیچ methodی promote نشد.

## Falsifier and limitations

اگر مزیت فقط در یک configuration ظاهر شود یا پس از cost ناپدید شود، hypothesis رد می‌شود. proxyها و implementation ساده limitation هستند.
