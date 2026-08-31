---
type: concept
domain: portfolio-management
maturity: developing
importance: high
confidence: low
created: 2026-08-23
updated: 2026-08-23
aliases: [Active Portfolio Management]
tags: [portfolio, active, implementation]
sources: [SRC-101]
related: [[Passive Management]], [[Benchmarking]], [[Active Share]], [[Tracking Error]], [[Factor Attribution]], [[Transaction Costs]], [[Portfolio Constraints]]
verification_status: unverified
---

# Active Management

## Definition

active management به انتخاب securities، factor tilts، timing، allocation یا implementation با هدفی متفاوت از صرفِ دنبال‌کردن benchmark اشاره دارد. mandate ممکن است absolute-return، relative-return یا liability-aware باشد؛ بنابراین نام active به‌تنهایی objective یا skill را تعیین نمی‌کند.

## Decision chain

`Objective/benchmark → investable universe → thesis or signal → portfolio constraints → trade/execution → attribution and review`.

`SRC-101` نشان می‌دهد که یک provider می‌تواند هم active و هم index offering داشته باشد؛ این صرفاً evidence وجود عرضه است، نه دلیل برتری active management یا شواهد skill در هر strategy.

## Evaluation boundary

مقایسه با [[Passive Management]] باید پس از cost، tax، turnover، risk exposure، capacity، benchmark و horizon انجام شود. [[Active Share]] یا return خام به‌تنهایی کیفیت تصمیم فعال را ثابت نمی‌کنند؛ attribution و out-of-sample discipline لازم‌اند.

## Open question

برای یک segment مشخص، کدام active decision واقعاً قابل‌توضیح، قابل‌اجرا و پس از هزینه قابل‌ارزیابی است؟
