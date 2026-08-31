---
type: metric
domain: performance
maturity: developing
importance: high
confidence: high
created: 2026-08-23
updated: 2026-08-23
aliases: [Jensen's Alpha, Jensen Alpha]
tags: [performance, alpha, capm, regression]
sources: [SRC-125]
related: [[Portfolio Performance]], [[CAPM]], [[Beta]], [[Factor Attribution]], [[Benchmarking]], [[Active Share]]
verification_status: verified
---

# Jensen Alpha

## Definition

intercept برآوردشده از رگرسیون بازده مازاد پرتفوی بر بازده مازاد market، در نسخهٔ تک‌عاملی [[CAPM]]. alpha مثبتِ برآوردشده یعنی بازدهِ sample از آنچه مدل با beta برآوردشده توضیح می‌دهد بیشتر بوده است.

## Evidence and method

SRC-125 این measure را برای ارزیابی صندوق‌های mutual در ۱۹۴۵–۱۹۶۴ به کار می‌برد و بر نیاز به برآورد آماری، خطای معیار و significance تأکید دارد. مقاله assumptions مدل قیمت‌گذاری سرمایه، proxy بازار، نرخ بدون‌ریسک و ثبات پارامتر ریسک را صریح می‌کند.

## Interpretation limits

alpha تخمین‌زده‌شده به model specification، benchmark، factor omission، frequency، هزینه، survivorship، backtest selection و تغییر beta حساس است. alpha sample، forecastability یا مهارت مدیر در آینده را ثابت نمی‌کند و برای exposureهای چندعاملی/غیرخطی ممکن است ناکافی باشد.

## Source boundary

SRC-125 تعریف و روش تک‌عاملی و sample تاریخی مقاله را پشتیبانی می‌کند؛ استفادهٔ عملی نیازمند مدل مناسب، data lineage و protocol مستقل است.
