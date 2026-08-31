---
type: method
domain: factor-investing
maturity: developing
importance: medium
confidence: medium
created: 2026-08-23
updated: 2026-08-23
aliases: [Trend Following, Time-Series Momentum]
tags: [factor, systematic]
sources: [SRC-116]
related: [[Momentum Factor]], [[Factor Investing MOC]], [[Tail Risk]], [[Transaction Costs]]
verification_status: verified
---

# Trend Following

## Definition

Trend Following یا time-series momentum، برای هر instrument از جهت بازده گذشتهٔ همان instrument signal می‌سازد؛ این با [[Momentum Factor]] مقطعی فرق دارد که winners را نسبت به losers در cross-section مقایسه می‌کند. signal، horizon، rebalance، volatility scaling و constraintها بخشی از تعریف strategy هستند، نه جزئیات اختیاری.

## Evidence scope

Moskowitz، Ooi و Pedersen در `SRC-116` 58 قرارداد liquid در futuresِ equity index، currency، commodity و bond را بررسی کرده‌اند. مقاله persistence بازده را در افق‌های 1 تا 12 ماه و partial reversal در افق‌های طولانی‌تر گزارش می‌کند. این evidence دربارهٔ قراردادها، دوره و protocol مطالعه است؛ به سهام انفرادی، بازار ایران، data vendor دیگر یا محصول live تعمیم خودکار ندارد.

## Implementation and risk

یک implementation معمول direction را با return lagged می‌سازد و exposure را با volatility ex-ante scale می‌کند، اما انتخاب look-back/holding window، estimator volatility، roll، margin، financing، liquidity و transaction cost می‌تواند نتیجه را تغییر دهد. strategy در reversal/whipsaw آسیب‌پذیر است: مطالعهٔ مرجع نیز lossهای تندِ پایان بحران و reversal را گزارش می‌کند؛ بنابراین «crisis protection» یا «crisis alpha» برچسب تضمین‌شده نیست.

## Portfolio application

در [[Factor Investing MOC]]، trend following را باید در کنار correlation، tail behavior، leverage و capacity آزمود. هر allocation نیازمند investable universe، contract specification، roll/cost methodology و out-of-sample protocol است؛ gross backtest evidence تصمیم سرمایه‌گذاری نیست.

## Open questions

- آیا signal پس از هزینه، margin و roll در universe هدف پایدار می‌ماند؟
- حساسیت نتیجه به horizon و volatility target چیست؟
- آیا ترکیب با [[Tail Risk]] واقعاً loss profile را بهبود می‌دهد یا فقط در sampleهای بحران ظاهر می‌شود؟

## Sources

`SRC-116` در [[Source Ledger]]؛ یک مطالعهٔ empirical مشخص، نه اثبات عملکرد آینده یا مناسب‌بودن strategy.
