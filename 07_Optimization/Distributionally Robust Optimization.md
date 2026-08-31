---
type: method
domain: optimization
subdomain: uncertainty-aware-optimization
maturity: developing
importance: high
confidence: high
created: 2026-08-23
updated: 2026-08-23
aliases: [Distributionally Robust Optimization, DRO]
tags: [optimization, uncertainty, robust-optimization, portfolio]
sources: [SRC-128]
related: [[Portfolio Optimization]], [[Robust Optimization]], [[Estimation Risk]], [[Covariance Matrix]], [[Bayesian Portfolio Optimization]], [[Model Risk]], [[Backtesting]], [[Transaction Costs]]
verification_status: verified
---

# Distributionally Robust Optimization

## Definition

Distributionally Robust Optimization (DRO) تصمیمی را بر مبنای بدترین یا محافظه‌کارانه‌ترین outcome در یک مجموعهٔ صریح از distributionهای محتمل (ambiguity set) انتخاب می‌کند. تفاوت آن با [[Robust Optimization]] پارامتری در این است که عدم‌قطعیت می‌تواند به خودِ distribution بازده و moments آن مربوط باشد، نه فقط یک estimate نقطه‌ای از parameterها.

## Methodological evidence

SRC-128 مدلی با uncertainty در شکل distribution و moments مانند mean و covariance ارائه می‌کند و confidence region برای mean/covariance را به ambiguity set متصل می‌سازد. مقاله نشان می‌دهد برای طیفی از cost functionها، صورت‌بندی min–max قابل‌حل است و یک مثال portfolio selection دارد. این ادعا دربارهٔ formulation و مثالِ مقاله است، نه تضمین عملکرد همهٔ allocationها.

## Design choices

1. مشخص‌کردن loss/objective و constraintهای [[Portfolio Optimization]].
2. تعریف ambiguity set از data، moments، فاصله یا confidence level.
3. حل objective تحت بدترین distribution مجاز.
4. ارزیابی sensitivity نسبت به اندازهٔ set، estimation window، turnover و [[Transaction Costs]].
5. ثبت protocol و آزمون out-of-sample در [[Backtesting]].

## Portfolio application

DRO می‌تواند پاسخ به [[Estimation Risk]] باشد، به‌ویژه وقتی mean/covariance یا شکل distribution نامطمئن‌اند. اما set بیش از حد بزرگ ممکن است portfolio را بیش‌ازحد محافظه‌کار، کم‌تنوع یا پرهزینه کند؛ set کوچک نیز robustness ظاهری می‌سازد. selectionِ set بخشی از [[Model Risk]] است.

## Relation to alternatives

- [[Robust Optimization]]: عدم‌قطعیت parameter/scenario را مستقیم robust می‌کند؛ مرز عملی میان آن و DRO به formulation بستگی دارد.
- [[Bayesian Portfolio Optimization]]: uncertainty را با prior/posterior model می‌کند؛ DRO لزوماً prior probabilistic واحدی را نمی‌پذیرد.
- [[Covariance Matrix]] و shrinkage: ورودی‌های estimate را بهبود می‌دهند، اما ambiguity set یا objective را به‌تنهایی تعیین نمی‌کنند.

## Limitations

هیچ ambiguity set «صحیح» جهان‌شمولی وجود ندارد. دادهٔ تاریخی، regime shift، heavy tails، missing data، leverage و implementation friction می‌توانند نتیجه را تغییر دهند. برتری نسبت به MVO، risk parity یا روش دیگر فقط با protocol ازپیش‌تعریف‌شده، data مناسب و هزینه‌های واقعی قابل‌آزمون است.

## Source boundary

SRC-128 برای formulation moment-uncertainty و مثال portfolio selection به‌کار رفته است. این note recommendation، calibration یا claim عملکردی برای بازار/پرتفوی خاص ندارد.
