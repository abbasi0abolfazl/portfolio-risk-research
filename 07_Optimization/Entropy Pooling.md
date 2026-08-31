---
type: method
domain: portfolio-optimization
subdomain: Bayesian / entropy methods
maturity: developing
importance: medium
confidence: medium
created: 2026-08-23
updated: 2026-08-23
aliases: [Entropy Pooling]
tags: [optimization, entropy, views]
sources: [SRC-115]
related: [[Bayesian Statistics]], [[Information Theory]], [[Black-Litterman]], [[Portfolio Optimization]], [[Scenario Analysis]]
verification_status: verified
---

# Entropy Pooling

## Definition

Entropy Pooling (EP) prior distribution را با مجموعه‌ای از viewها/constraintها ترکیب می‌کند و posteriorی می‌سازد که، در میان distributionهای سازگار با آن viewها، کمترین فاصلهٔ relative entropy (Kullback–Leibler) را از prior دارد. در نمایش گسسته با probabilityهای prior `p` و posterior `q`:

`q* = argmin(q ∈ V) Σ q_j ln(q_j / p_j)`

که `V` مجموعهٔ distributionهای سازگار با viewها است. این formulation «درست بودن» prior یا view را اثبات نمی‌کند؛ فقط ruleِ تغییر distribution را تحت specification انتخاب‌شده تعریف می‌کند.

## Inputs and output

ورودی‌ها یک market/risk-factor model به‌عنوان prior، سناریوها یا distribution، و viewهای قابل‌فرمول‌بندی‌اند؛ view می‌تواند expectation، median، volatility، correlation، tail behavior، ranking یا شرط غیرخطی باشد. خروجی posterior probabilities/distribution است که بعداً می‌تواند به risk measurement، [[Scenario Analysis]] یا [[Portfolio Optimization]] وارد شود.

## Confidence

در چارچوب Meucci، confidence کمتر از کامل می‌تواند posteriorِ حاصل از view کامل را با prior opinion-pool کند. confidence یک input حاکمیتی است، نه estimate خودکارِ truth؛ منشأ، owner، تاریخ، واحد و دلیل هر view/confidence باید versioned شود.

## Portfolio application

روش می‌تواند پل میان [[Scenario Analysis]]، viewهای سرمایه‌گذار و [[Portfolio Optimization]] باشد، به‌ویژه وقتی views غیرnormal یا غیرخطی‌اند. data، prior، view confidence، mapping factor-to-P&L، horizon و optimizer downstream باید در artifact ثبت شوند؛ posterior distribution به‌تنهایی allocation decision نیست.

## Limitations and falsifiers

- prior، scenario generation، set constraintها و confidence نتیجه را شکل می‌دهند؛ weakly specified view می‌تواند posterior ظاهراً دقیق اما نامعتبر بسازد.
- numerical feasibility و stability باید با massِ prior، تعداد سناریو، constraint compatibility و sensitivity بررسی شود.
- viewهای متناقض، دادهٔ stale یا mapping اشتباه از factor به instrument می‌توانند نتیجه را بی‌اعتبار کنند.
- روش‌شناسی معرفی‌شده در `SRC-115` performance، outperforming MVO یا مناسب‌بودن برای داده/بازار خاص را اثبات نمی‌کند؛ آن ادعاها به protocol و out-of-sample experiment نیاز دارند.

## Sources

`SRC-115` در [[Source Ledger]]؛ منبع definition و family روش است، نه توصیهٔ سرمایه‌گذاری یا evidence عملکرد.
