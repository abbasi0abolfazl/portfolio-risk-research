---
type: tool
domain: quantitative-finance
maturity: evergreen
importance: high
confidence: high
created: 2026-08-31
updated: 2026-08-31
aliases: [statsmodels, statsmodels package]
tags: [tool, python, econometrics, time-series, statistics, regression]
sources: [SRC-054, SRC-157]
related: [[Econometrics]], [[Financial Econometrics]], [[Time Series]], [[Factor Investing MOC]], [[CAPM]]
verification_status: verified
---

# statsmodels (Python Library)

## معرفی

‏`statsmodels` یک ماژول تخصصی پایتون برای برازش مدل‌های آماری، اجرای آزمون‌های فرضیه و اکتشاف داده‌های اقتصادسنجی است. این کتابخانه پایه‌ای برای تحلیل‌های تجربی بازارهای مالی و ساخت فاکتورهای ریسک به شمار می‌رود. [[Source Ledger]] SRC-157.

## ماژول‌ها و ابزارهای کلیدی

- **رگرسیون‌های خطی و غیرخطی**: حداقل مربعات معمولی (OLS)، رگرسیون وزنی (WLS)، حداقل مربعات عمومی (GLS) و رگرسیون چندکی (Quantile Regression) همراه با خطاهای استاندارد استوار (Newey-West HAC).
- **تحلیل سری‌های زمانی (TSA)**: مدل‌های خودهمبسته میانگین متحرک (ARMA / ARIMA / SARIMAX)، فیلتر هودریک-پرسکات (HP Filter) و مدل‌های فاکتور پویا.
- **مدل‌های چندمتغیره زمانی**: مدل خودرگرسیون برداری (VAR)، مدل‌های تصحیح خطای برداری (VECM) و آزمون‌های علیت گرنجر.

## کاربرد در پورتفوی و قیمت‌گذاری دارایی‌ها

- برآورد بتای دارایی‌ها ([[Beta]]) و آزمون مدل‌های عاملی نظیر سه‌عاملی فاما-فرنچ ([[Fama French 1993 - Common Risk Factors]]).
- پیاده‌سازی استراتژی‌های آربیتراژ آماری و جفت‌های معاملاتی (Pairs Trading) با استفاده از آزمون‌های هم‌جمعی انگلی-گرنجر و یوهانسن.
