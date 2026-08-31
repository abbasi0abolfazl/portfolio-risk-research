# Research Backlog

## High Priority

- [[Mean-Variance Optimization]] در برابر [[Robust Optimization]] پس از هزینه معاملات.
- پایداری covariance و correlation در بحران‌ها.
- نقشه قابلیت‌های نرم‌افزارهای portfolio/risk در بازارهای بین‌المللی و ایران.
- خواندن full text و استخراج method/data/limitations برای paper notes SRC-020 تا SRC-023؛ فعلاً Black--Litterman و Merton تنها در حد metadata/publisher scope ثبت شده‌اند و نباید به‌عنوان شواهد تجربی استفاده شوند.

## Evidence-remediation queue

این صف فقط برای بدهی‌های محتواییِ high-priority است. MOCها، templateها و logهای خالی عمداً source ID نمی‌گیرند، مگر اینکه خودشان ادعای بیرونی مستقل اضافه کنند. `blocked` یک توقفِ قابل‌مشاهده است، نه تکمیل کار.

| ID | Evidence gap | Owner role | Exit artifact | State |
|---|---|---|---|---|
| EVD-001 | full-text paper notes برای SRC-020 تا SRC-023؛ SRC-020 اکنون فقط از copy غیرcanonical text-inspected است | research lead | method/data/limitations و source link در هر paper note؛ نسخهٔ مجاز برای citation دقیق | in-progress |
| EVD-002 | [[Question 01 - Covariance Stability]] و [[Question 02 - HRP Robustness]] method evidence دارند، اما factor-covariance scope و تصمیمِ دادهٔ investable هنوز کامل نیست | quant researcher | protocol ازپیش‌ثبت‌شده، manifest investable و decision record حساسیت/فalsifier | in-progress |
| EVD-003 | [[Question 10 - Analytics API Demand]]، [[Question 11 - Risk Monitoring Value]] و ایده‌های تجاری، customer evidence ندارند | commercial lead | entry رضایت‌مند در [[Commercial Evidence Log]]؛ بدون جعل interview/pilot | open |
| EVD-004 | coverage/مجوز/متن رسمی ایران تأیید نشده است | Iran research lead | source رسمیِ تاریخ‌دار یا ثبت صریحِ عدم‌دسترسی و محدودهٔ قابل‌استفاده | blocked |
| EVD-005 | [[Experiment 001 - Allocation Robustness]] فقط proxy غیرتجاری دارد | data steward | manifest investable با license، corporate actions و calendar تأییدشده | blocked |

## Medium Priority

- [[Factor Investing]] در بازارهای نوظهور.
- replication محدود [[Jegadeesh Titman 1993 - Momentum]] با cost و capacity sensitivity.
- تعریف و آزمون factorهای quality، carry، low-volatility و liquidity با یکسان‌سازی universe و rebalance.
- مدل‌سازی liquidity-adjusted risk.
- credit migration، recovery و wrong-way risk در assetهای ایران.
- duration/convexity و scenarioهای curve برای fixed income.
- margin، basis و counterparty risk در derivatives.
- مقایسه strategic، tactical و dynamic allocation با turnover و governance واقعی.
- بررسی implementation و data model برای [[Portfolio Risk Engine]] و [[Portfolio Monitoring]].
- اعتبارسنجی سناریوهای inflation و FX.

## Low Priority

- multi-agent portfolio management
- transformer-based financial models
- volatility derivatives

## Agent Documentation and Formatting

- نگه‌داری متن فارسیِ راست‌به‌چپ در تمام noteها، backlogها و گزارش‌های تولیدشده: اگر یک جمله یا bullet با واژهٔ انگلیسی آغاز می‌شود، پیش از آن کاراکتر راست‌به‌چپ (`U+200F`، نمایش‌داده‌شده به‌شکل `‏`) قرار بده. این قاعده برای لینک، نام فایل، URL یا code blockی که عمداً باید با لاتین آغاز شود اعمال نمی‌شود. پیش از تحویل، renderingِ Markdown و ترتیب متن دوزبانه را بازبینی کن.

## Needs Verification

- ادعاهای مربوط به محصولات تجاری، pricing و market gap.
- پوشش، license و هزینه datasets پیش از استفاده در آزمایش.
- گزارش فعلی [[Evidence Debt]] صفر note `verified` بدون source ID دارد؛ high-importance debt باقیمانده را بر پایهٔ منبع اولیه تکمیل یا در سطح `unverified` نگه دارید.

## Potential Experiments

- [[HRP]] vs [[Mean-Variance Optimization]] با shrinkage و turnover penalty.
- [[Experiment 001 - Allocation Robustness]] با data vintage و checksum ثبت‌شده.
- stress testing پرتفوی چنددارایی.
- retrieval evaluation برای پاسخ‌های سرمایه‌گذاری با citation.

## Commercial Research

- [[Portfolio Analytics API]]
- [[Automated Risk Monitoring]]
- [[Scenario Analysis Platform]]

## Dataset and Tool Due Diligence

- بررسی file-level definitions و license در [[Fama French Data Library]].
- انتخاب series و vintage مناسب در [[FRED and ALFRED]].
- بررسی access tier و license dataset در [[Nasdaq Data Link]].
- pin کردن نسخه‌های [[PyPortfolioOpt]] و [[Riskfolio-Lib]] پیش از نتیجه‌گیری.
- [[AI Investment Copilot]]
- دادهٔ investable با corporate-action adjustment، license تجاری و manifest قابل‌اعتبارسنجی برای Experiment 001.
