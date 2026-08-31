---
type: paper
domain: derivatives
maturity: evergreen
importance: high
confidence: high
created: 2026-08-31
updated: 2026-08-31
aliases: [Pricing of Options and Corporate Liabilities, Black-Scholes 1973]
tags: [paper, derivatives, option-pricing, no-arbitrage]
sources: [SRC-078, SRC-153]
related: [[Derivatives MOC]], [[Options]], [[Delta Hedging]], [[Dynamic Hedging]], [[Options Futures and Other Derivatives - Hull]]
verification_status: verified
---

# The Pricing of Options and Corporate Liabilities - Black & Scholes (1973)

## مشخصات کتاب‌شناختی

Black, Fischer and Myron Scholes (1973), *Journal of Political Economy*, 81(3), 637–654. [[Source Ledger]] SRC-153.

## پرسش پژوهش

چگونه می‌توان ارزش منصفانه یک قرارداد اختیار معامله خرید اروپایی (European Call Option) را بر مبنای اصل عدم آربیتراژ و پوشش ریسک پویا تعیین کرد؟

## متدولوژی و صورت‌بندی ریاضی

مقاله با فرض حرکت برونی هندسی (Geometric Brownian Motion) برای قیمت سهم پایه با واریانس ثابت $\sigma^2$ و نرخ بهره بدون ریسک $r$، یک پورتفوی خنثی از ریسک شامل موقعیت خرید سهم و فروش قرارداد اختیار معامله تشکیل می‌دهد:
- با تعدیل مداوم نسبت پوشش ([[Delta Hedging]]) در زمان پیوسته، ریسک تصادفی قیمت سهم حذف شده و بازده پورتفو باید دقیقاً برابر با نرخ بدون ریسک باشد.
- حل معادله دیفرانسیل جزئی حاکم، به فرمول بسته مشهور بلک-شولز منجر می‌شود:
  $$C(S, t) = S_t N(d_1) - K e^{-r(T-t)} N(d_2)$$
  که در آن:
  $$d_1 = \frac{\ln(S/K) + (r + \sigma^2/2)(T-t)}{\sigma \sqrt{T-t}}, \quad d_2 = d_1 - \sigma \sqrt{T-t}$$

## دلالت‌ها و محدودیت‌ها

- این مدل نیازی به بازده مورد انتظار سهم ($\mu$) ندارد که کشف بسیار بزرگی در قیمت‌گذاری خنثی از ریسک بود.
- محدودیت‌ها: فرضیات نوسان ثابت، امکان بازتنظیم مداوم و بدون هزینه، عدم وجود پرش قیمتی (Jumps) و توزیع لگ‌نرمال بازده‌ها در بحران‌های مالی واقعی نقض می‌شوند.
