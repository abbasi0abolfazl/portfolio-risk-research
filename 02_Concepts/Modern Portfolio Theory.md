---
type: theory
domain: portfolio-management
maturity: developing
importance: high
confidence: high
created: 2026-08-23
updated: 2026-08-23
aliases: [MPT, Modern Portfolio Theory]
tags: [portfolio-theory]
sources: [SRC-001, SRC-002]
related: [[Mean-Variance Optimization]], [[Efficient Frontier]], [[CAPM]], [[Estimation Risk]]
verification_status: verified
---

# Modern Portfolio Theory

## تعریف

چارچوبی برای انتخاب ترکیب دارایی‌ها با توجه به بازده مورد انتظار و ریسک مشترک آن‌ها؛ در نسخه کلاسیک ریسک با variance/covariance نمایش داده می‌شود.

## فرض‌ها و ریاضیات

برای وزن‌های `w`، بازده مورد انتظار `μ` و ماتریس کوواریانس `Σ`:

`E[R_p] = wᵀμ` و `Var(R_p) = wᵀΣw`، با محدودیت‌هایی مانند `1ᵀw = 1`.

## کاربرد

[[Portfolio Optimization]] از این چارچوب برای ساخت [[Efficient Frontier]] استفاده می‌کند.

## محدودیت‌ها

برآورد μ و Σ ناپایدار است؛ توزیع‌ها ممکن است non-normal باشند؛ هزینه معاملات، مالیات، نقدشوندگی و regime shifts در مدل ساده غایب‌اند. این محدودیت‌ها به [[Estimation Risk]] و [[Robust Optimization]] وصل می‌شوند.

## مناقشه

[[Risk Parity]] بر توزیع ریسک تمرکز دارد، در حالی که MPT به بازده مورد انتظار حساس است. هیچ‌کدام بدون فرض‌ها برنده قطعی نیستند.

## Sources

[[Source Ledger]]؛ SRC-001 و SRC-002.

