---
type: paper
domain: optimization
maturity: developing
importance: high
confidence: high
created: 2026-08-31
updated: 2026-08-31
aliases: [Fully Flexible Views, Meucci 2008, Entropy Pooling Paper]
tags: [paper, entropy-pooling, subjective-views, portfolio-optimization]
sources: [SRC-115, SRC-154]
related: [[Entropy Pooling]], [[Portfolio Optimization MOC]], [[Black-Litterman]], [[Scenario Analysis]]
verification_status: verified
---

# Fully Flexible Views: Theory and Practice - Meucci (2008)

## استناد کتاب‌شناختی

Meucci, Attilio (2008), *Risk*, 21(10), 97–102. [[Source Ledger]] SRC-154.

## مسئله و نوآوری

مدل کلاسیک [[Black-Litterman]] تنها قادر به پردازش دیدگاه‌های خطی سرمایه‌گذار بر روی بازده‌های انتظاری تحت فرض توزیع نرمال است. این مقاله روش انتروپی تجمیعی ([[Entropy Pooling]]) را معرفی می‌کند که امکان اعمال هر نوع دیدگاه (دیدگاه‌های مربوط به نوسان، کوواریانس، رتبه‌بندی ترتیبی، چولگی، سناریوهای شرطی یا نامتقارن) را بر روی توزیع‌های توأم دلخواه و غیرپارامتریک فراهم می‌سازد.

## روش‌شناسی ریاضی

فرض کنید توزیع پیشین بازار با مجموعه‌ای از سناریوها با احتمالات اولیه $p = (p_1, \dots, p_S)$ مشخص شده باشد. با ورود دیدگاه‌های سرمایه‌گذار به صورت قیود $V \tilde{p} \le v$، بردار احتمالات پسین $\tilde{p}$ از طریق کمینه‌سازی واگرایی کولبک-لایبلر (نسبت انتروپی متقابل) به دست می‌آید:
$$\min_{\tilde{p}} \sum_{s=1}^S \tilde{p}_s \ln \left( \frac{\tilde{p}_s}{p_s} \right)$$
تحت قیود دیدگاه‌ها و قید نرمال‌بودن احتمال ($\sum \tilde{p}_s = 1$).

## اهمیت در مدیریت سبد دارایی

- قابلیت مدل‌سازی ریسک دم و سناریوهای غیرخطی بدون نیاز به تغییر پارامتریک کل ساختار داده‌ها.
- امکان ترکیب پژوهش‌های کیفی، تحلیل‌های کلان و مدل‌های کمی در یک چارچوب بهینه‌سازی سازگار.
