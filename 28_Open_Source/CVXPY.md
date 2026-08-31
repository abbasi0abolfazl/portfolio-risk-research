---
type: tool
domain: quantitative-finance
maturity: developing
importance: high
confidence: high
created: 2026-08-31
updated: 2026-08-31
aliases: [CVXPY, Convex Optimization in Python]
tags: [open-source, optimization, python, convex-programming]
sources: [SRC-055, SRC-130]
related: [[Convex Optimization]], [[Portfolio Optimization]], [[Mean-Variance Optimization]], [[PyPortfolioOpt]], [[Riskfolio-Lib]]
verification_status: verified
---

# CVXPY

## معرفی

‏CVXPY یک زبان مدل‌سازی شی‌گرا و متن‌باز در پایتون برای مسائل [[Convex Optimization]] است که توسط Steven Diamond و Stephen Boyd توسعه یافته است. این کتابخانه به پژوهشگران اجازه می‌دهد مسائل بهینه‌سازی را با سینتکس ریاضی طبیعی بیان کنند و سپس مسئله را به صورت خودکار به فرم‌های استاندارد مخروطی (Conic Form) تبدیل کرده و به حل‌کننده‌های مختلف (مانند OSQP، SCS، ECOS، Clarabel، Mosek) ارسال کند.

## نقش در بهینه‌سازی پرتفوی

‏CVXPY هسته محاسباتی بسیاری از کتابخانه‌های پیشرفته مدیریت پورتفوی از جمله [[PyPortfolioOpt]] و [[Riskfolio-Lib]] است. از این ابزار برای حل انواع مسائل زیر استفاده می‌شود:
- بهینه‌سازی میانگین-واریانس ([[Mean-Variance Optimization]]) با قیود خطی، نامساوی و بخش‌بندی دارایی‌ها
- بهینه‌سازی با سنجه‌های ریسک دم مانند [[Value at Risk]] و [[Expected Shortfall]]
- بهینه‌سازی استوار ([[Robust Optimization]]) و [[Distributionally Robust Optimization]]
- بهینه‌سازی L1/L2 Regularized برای کاهش گردش معاملاتی ([[Turnover]]) و خطای برآورد

## محدودیت‌ها و ملاحظات

- پایبندی به قواعد Disciplined Convex Programming (DCP): مسئله باید محدب باشد؛ در غیر این صورت توسط parser رد می‌شود.
- سربار تبدیل مسئله (Canonicalization Overhead) در ابعاد بسیار بزرگ (هزاران دارایی در فرکانس بالا) ممکن است نسبت به حل‌کننده‌های C++ کندتر باشد.
- انتخاب Solver متناسب با ساختار مسئله (QP, SOCP, SDP) مستقیماً بر دقت عددی و زمان حل اثرگذار است.
