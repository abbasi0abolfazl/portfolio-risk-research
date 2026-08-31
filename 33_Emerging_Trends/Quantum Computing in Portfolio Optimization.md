---
type: trend
domain: quantitative-finance
maturity: developing
importance: medium
confidence: high
created: 2026-08-31
updated: 2026-08-31
aliases: [Quantum Computing in Finance, Quantum Portfolio Optimization]
tags: [trend, quantum-computing, optimization, algorithms]
sources: [SRC-149]
related: [[Portfolio Optimization]], [[Mean-Variance Optimization]], [[Monte Carlo]], [[Non-convex Optimization]]
verification_status: verified
---

# Quantum Computing in Portfolio Optimization

## صورت‌بندی مسئله و مزیت‌های تئوریک

بسیاری از مسائل واقعی بهینه‌سازی پورتفوی با حضور قیود عدد صحیح (مانند حداقل اندازه لات معامله [[Minimum Trade Sizes]]، محدودیت تعداد دارایی‌ها یا Cardinality Constraints، و هزینه‌های معامله غیرمحدب) در دسته مسائل NP-Hard قرار می‌گیرند. الگوریتم‌های کوانتومی پتانسیل کاهش مرتبه پیچیدگی این مسائل را دارند:
- **مدل‌سازی به فرم QUBO**: تبدیل بهینه‌سازی پرتفوی غیرمحدب به مسئله Quadratic Unconstrained Binary Optimization جهت اجرا بر روی پردازنده‌های کوانتومی (Quantum Annealers مانند D-Wave) یا الگوریتم‌های QAOA در سیستم‌های گیت‌محور.
- **شبیه‌سازی مونت کارلو کوانتومی (Quantum Monte Carlo)**: استفاده از Quantum Amplitude Estimation برای دستیابی به تسریع درجه دوم (Quadratic Speedup) در محاسبه ارزش در معرض ریسک ([[Value at Risk]]) و قیمت‌گذاری مشتقات پیچیده.

## موانع سخت‌افزاری دوران NISQ

- سیستم‌های کوانتومی فعلی در عصر Noisy Intermediate-Scale Quantum (NISQ) دارای تعداد کیوبیت‌های محدود، نرخ خطای بالا و زمان همدوسی کوتاه هستند.
- در ابعاد تجاری فعلی، الگوریتم‌های کلاسیک بهینه‌سازی محدب و تقریب‌های ابتکاری کلاسیک همچنان از نظر کارایی، هزینه و پایداری برترند.
