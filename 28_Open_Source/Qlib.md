---
type: tool
domain: quantitative-finance
maturity: developing
importance: medium
confidence: high
created: 2026-08-31
updated: 2026-08-31
aliases: [Qlib, Microsoft Qlib]
tags: [open-source, machine-learning, backtesting, ai-investing]
sources: [SRC-131]
related: [[Machine Learning MOC]], [[Supervised Learning]], [[Deep Learning]], [[Factor Investing MOC]]
verification_status: verified
---

# Qlib

## معرفی

‏Qlib یک پلتفرم منبع‌باز مبتنی بر هوش مصنوعی برای سرمایه‌گذاری کمی است که توسط گروه تحقیقاتی مایکروسافت (Microsoft Research) توسعه یافته است. این چارچوب برای پوشش تمام مراحل زنجیره ارزش تحقیق کمی شامل آماده‌سازی داده‌ها، استخراج ویژگی، آموزش مدل، ارزیابی سیگنال و شبیه‌سازی استراتژی طراحی شده است.

## معماری و قابلیت‌ها

- لایه داده ساخت‌یافته و پرسرعت: ذخیره‌سازی داده‌های تاریخی با فرمت فشرده باینری برای دسترسی سریع در آموزش مدل‌های آماری و یادگیری ماشین.
- ماژول‌های آماده یادگیری ماشین: شامل مدل‌های خطی، درخت‌های تصمیم تقویت‌شده (LightGBM، XGBoost، CatBoost) و مدل‌های یادگیری عمیق زمانی (LSTM، GRU، Transformer-based).
- شبیه‌ساز معاملات و پورتفوی: امکان اجرای بک‌تست با لحاظ محدودیت‌های معامله، لغزش قیمت ([[Slippage]]) و هزینه معاملات ([[Transaction Costs]]).

## مرزهای پژوهشی و شواهد

- خروجی‌های پیش‌فرض و مدل‌های موجود در Qlib نمونه‌های آکادمیک هستند و عملکرد واقعی در بازارهای برون‌نمونه بدون کالیبراسیون و لحاظ دقیق نقدشوندگی تضمین نمی‌شود.
- برای بازارهای نوظهور و ایران نیاز به پیاده‌سازی data pipeline سفارشی و تنظیم تقویم معاملاتی دارد.
