---
type: tool
domain: quantitative-finance
maturity: evergreen
importance: high
confidence: high
created: 2026-08-31
updated: 2026-08-31
aliases: [arch, arch package, GARCH in Python]
tags: [tool, python, garch, volatility, time-series, econometrics]
sources: [SRC-031, SRC-156]
related: [[GARCH]], [[Stochastic Volatility]], [[Risk Models MOC]], [[Quantitative Finance MOC]], [[Value at Risk]]
verification_status: verified
---

# arch (Python Library)

## معرفی

‏`arch` یک پکیج استاندارد و قدرتمند در پایتون برای تخمین و کالیبراسیون مدل‌های ناهم‌واریانسی شرطی خودرگرسیونی ([[GARCH]]) و آزمون‌های سری زمانی اقتصادسنجی است که توسط Kevin Sheppard توسعه داده شده است. [[Source Ledger]] SRC-156.

## قابلیت‌های مدل‌سازی نوسان

- پشتیبانی از خانواده مدل‌های GARCH: مدل‌های متقارن (GARCH(p,q)) و نامتقارن برای ثبت اثر اهرم مانند EGARCH، GJR-GARCH و TARCH.
- توزیع‌های خطای متنوع: توزیع نرمال، تی-استیودنت (Student's t)، و توزیع‌های چوله (Skewed t) برای انعکاس دم‌های ضخیم در بازده دارایی‌ها.
- آزمون‌های ریشه واحد و مانایی: اجرای آزمون‌های پیشرفته آماری شامل Augmented Dickey-Fuller (ADF)، KPSS، Phillips-Perron و آزمون‌های هم‌جمعی.
- شبیه‌سازی و بوت‌استرپ: امکان اجرای Block Bootstrap و Stationary Bootstrap برای برآورد فواصل اطمینان و آزمون‌های استوار فرضیه.

## پیوند در معماری مدیریت ریسک

این کتابخانه برای پیش‌بینی نوسانات پویا در افق‌های زمانی کوتاه‌مدت، کالیبراسیون سنجه‌های [[Value at Risk]] و [[Expected Shortfall]] شرطی در موتورهای ریسک سازمانی کاربرد بنیادین دارد.
