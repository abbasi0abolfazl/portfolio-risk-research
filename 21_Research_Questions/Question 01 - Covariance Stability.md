---
type: research-question
domain: quantitative-finance
maturity: seed
importance: high
confidence: low
created: 2026-08-23
updated: 2026-08-23
aliases: [Covariance Stability]
tags: [question, covariance]
sources: [SRC-031, SRC-032, SRC-071]
related: [[Covariance Matrix]], [[Estimation Risk]], [[Stress Testing]]
verification_status: unverified
---

# Question 01 - Covariance Stability

آیا covariance estimatorهای مختلف در rolling/walk-forward و regimeهای بحران، برای allocation و risk forecast پایداری کافی دارند؟

## Hypothesis

shrinkage یا factor covariance در protocol مشخص، خطای forecast/risk realized کم‌تری از sample covariance دارد؛ این یک hypothesis قابل‌ابطال است.

## Data and method

مقایسه sample، shrinkage و factor model؛ معیارها: forecast error، realized portfolio risk، turnover و tail loss؛ تفکیک in-sample و out-of-sample الزامی است.

## Evidence base and boundary

`SRC-031` shrinkage covariance را به‌عنوان estimator مشخص معرفی می‌کند، `SRC-071` یک کلاس DCC برای covariance/correlation پویا ارائه می‌دهد و `SRC-032` خطر overfitting در ارزیابی backtest را مستند می‌کند. این‌ها **دلیل انتخاب candidate و discipline آزمون** هستند، نه شاهد اینکه هر estimator در universe این پرسش برتر است. factor covariance هنوز باید با specification و data lineage جدا ثبت شود.

## Output and decision

جدول حساسیت به window/regime/universe و artifact تکرارپذیر؛ فقط مدلی که در معیارهای ازپیش‌ثبت‌شده پایدار باشد وارد experiment بعدی می‌شود.

## Falsifier and limitations

اگر برتری با تغییر window، cost یا regime از بین برود، ادعای robustness رد می‌شود. proxy data و خطای برچسب‌گذاری regime محدودیت‌اند.
