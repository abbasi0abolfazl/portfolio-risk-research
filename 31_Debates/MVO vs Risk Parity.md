---
type: debate
domain: asset-allocation
maturity: developing
importance: high
confidence: low
created: 2026-08-23
updated: 2026-08-23
aliases: [Mean Variance vs Risk Parity]
tags: [debate, allocation]
sources: [SRC-001, SRC-031, SRC-035, SRC-038, SRC-080]
related: [[Mean-Variance Optimization]], [[Risk Parity]], [[HRP]], [[Estimation Risk]], [[Covariance Matrix]], [[Transaction Costs]], [[Portfolio Constraints]], [[Experiment 001 - Allocation Robustness]], [[Experiment 001 - Proxy Sensitivity Observation]]
verification_status: unverified
---

# MVO vs Risk Parity

## Argument A: Mean-Variance Optimization

MVO expected return و covariance را در objective وارد می‌کند و می‌تواند با views، constraints و utility/objective مشخص به یک مسئلهٔ تصمیم قابل‌تعریف پاسخ دهد. اگر objective سرمایه‌گذار و inputها واقعاً مشخص باشند، این شفافیتِ decision rule یک مزیت است.

## Evidence A and limits

`SRC-001` صورت‌بندی mean-variance را پایه‌گذاری می‌کند؛ `SRC-031` نشان می‌دهد covariance sample به estimation error حساس است و `SRC-038` انگیزهٔ robust formulation را توضیح می‌دهد. این منابع ثابت نمی‌کنند که MVO در هر universe یا پس از هزینه برتر است. expected return estimate، covariance، constraint و objective function همگی model risk دارند.

## Argument B: Risk Parity / Equal Risk Contribution

Risk parity سهم risk contribution را به‌جای expected-return forecast هدف می‌گیرد و در ERC معمولاً وزن‌ها را طوری تنظیم می‌کند که contributionهای risk برابر شوند. این می‌تواند dependence مستقیم به expected-return input را کاهش دهد، اما به [[Covariance Matrix]]، risk measure، constraint و در بعضی implementations به leverage/funding وابسته می‌ماند.

## Evidence B and limits

`SRC-080` خواص ERC و صورت‌بندی آن را بررسی می‌کند. این evidence به ساختار model و نمونه‌های مطالعه محدود است؛ leverage، financing cost، concentration، covariance regime، liquidity و crash behavior برای هر portfolio جداگانه باید آزمون شوند. ERC به‌خودی‌خود forecast return یا liability/objective سرمایه‌گذار را وارد نمی‌کند.

## Shared assumptions and failure modes

- هر دو طرف به universe، return measurement، covariance/risk estimate، rebalance calendar و constraint حساس‌اند.
- مقایسه بدون یکسان‌سازی leverage، cash/margin، transaction cost، tax، liquidity، capacity و benchmark ناعادلانه است.
- `SRC-035` هزینهٔ اجرا و `SRC-031` estimation error را به‌عنوان failure modeهای مشترک/مرتبط نشان می‌دهند؛ افزودن روش جدید، این risks را حذف نمی‌کند.
- HRP، robust و Bayesian methods alternativeهای دیگری‌اند و نباید صرفاً یک طرف این debate تلقی شوند.

## Fair comparison

فقط با یکسان‌سازی universe، leverage، liquidity، turnover، costs، rebalance، horizon و out-of-sample protocol؛ برتری عمومی فعلاً `unverified` است.

## Evidence boundary

`SRC-001` مبنای MVO، `SRC-038` صورت‌بندی robust، `SRC-080` ERC/risk parity، `SRC-031` estimation risk covariance و `SRC-035` هزینهٔ اجرا را پوشش می‌دهند. هیچ‌یک به‌تنهایی برتری MVO یا risk parity را خارج از assumptions/sample خود اثبات نمی‌کند؛ مقایسه باید با protocol [[Experiment 001 - Allocation Robustness]] باقی بماند.

## Current experimental observation

[[Experiment 001 - Proxy Sensitivity Observation]] در proxyهای French نشان می‌دهد ranking با universe/cost جابه‌جا می‌شود. این evidence explorary است و نتیجهٔ debate را تعیین نمی‌کند.

## Unresolved decision rule

برای یک mandate مشخص، روش تنها زمانی ترجیح دارد که تحت protocol ازپیش‌ثبت‌شده، پس از friction و در سناریوهای ازپیش‌تعریف‌شده، معیار decision مورد توافق را برآورده کند. [[Experiment 001 - Allocation Robustness]] هنوز با proxyهای غیرcommercial اجرا شده و این شرط را برای دادهٔ investable نمی‌بندد.
