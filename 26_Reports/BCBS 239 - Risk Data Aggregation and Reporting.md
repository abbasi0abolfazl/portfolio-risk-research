---
type: report
domain: risk-management
maturity: developing
importance: high
confidence: high
created: 2026-08-31
updated: 2026-08-31
aliases: [BCBS 239, Risk Data Aggregation Principles]
tags: [regulatory, risk-governance, data-architecture, reporting]
sources: [SRC-093, SRC-133]
related: [[Risk Management MOC]], [[Portfolio Risk Engine]], [[Portfolio Monitoring]], [[Operational Risk]]
verification_status: verified
---

# BCBS 239 - Principles for Effective Risk Data Aggregation and Risk Reporting

## شناسنامه سند

سند رسمی کمیته نظارت بر بانکداری بال (Basel Committee on Banking Supervision) تحت عنوان «اصول تجمیع مؤثر داده‌های ریسک و گزارش‌گری ریسک» در سال ۲۰۱۳. [[Source Ledger]] SRC-133.

## هدف و چارچوب

پس از بحران مالی ۲۰۰۸، مشخص شد بسیاری از موسسات مالی بزرگ قادر به تجمیع سریع و دقیق تعهدات ریسک در سراسر گروه‌های مالی و نهادهای فرعی خود در زمان بحران نبودند. BCBS 239 شامل ۱۴ اصل در ۴ محور کلیدی است:
1. **حاکمیت و زیرساخت (Governance and Infrastructure)**: مسئولیت هیئت‌مدیره، معماری یکپارچه داده و استمرار تجمیع در زمان بحران.
2. **قابلیت‌های تجمیع داده ریسک (Risk Data Aggregation Capabilities)**: دقت، یکپارچگی، کامل‌بودن، به‌موقع بودن و سازگاری داده‌ها در سراسر سازمان.
3. **شیوه‌های گزارش‌گری ریسک (Risk Reporting Practices)**: دقت، جامعیت، وضوح و توزیع به موقع گزارش‌های ریسک برای تصمیم‌گیری مدیران.
4. **بررسی و نظارت مستمر (Supervisory Review)**: ارزیابی دوره‌ای انطباق توسط ناظران بانکی.

## دلالت‌های طراحی سیستم‌های مدیریت ریسک

- لزوم تعریف فرهنگ اصطلاحات واحد (Data Dictionary) و شناسه‌های مشترک مانند LEI.
- اجتناب از فرآیندهای دستی و صفحات گسترده غیراستاندارد در محاسبه شاخص‌های حساس ریسک.
- طراحی موتورهای ریسک ([[Portfolio Risk Engine]]) با قابلیت پاسخ‌گویی برخط در سناریوهای استرس.
