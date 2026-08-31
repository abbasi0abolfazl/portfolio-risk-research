---
type: concept
domain: factor-investing
maturity: developing
importance: medium
confidence: medium
created: 2026-08-23
updated: 2026-08-23
aliases: [Carry Factor]
tags: [factor, macro]
sources: [SRC-118]
related: [[Factor Investing MOC]], [[Currency Risk]], [[Interest-Rate Risk]], [[Tail Risk]]
verification_status: unverified
---

# Carry Factor

## Definition

Carry یک family از exposureهاست که معمولاً از نگه‌داری دارایی با yield/forward-discount/roll-yield بالاتر در برابر funding یا دارایی کم-carry شکل می‌گیرد. definition عملیاتی به asset class وابسته است: currency carry، bond carry، commodity roll yield و option carry یک construction واحد نیستند و نباید با یک premium واحد ادغام شوند.

## Currency-carry evidence

`SRC-118` در بازار FX، portfolioهای ماهانهٔ ارز را بر اساس forward discount مرتب می‌کند و slope factorِ high-minus-low interest-rate currencies را مطالعه می‌کند. مقاله گزارش می‌کند ارزهای نرخ‌بهره‌بالا exposure بیشتری به این عامل دارند و این عامل بخش بزرگی از variation مقطعیِ average excess returnها را در sample توضیح می‌دهد؛ تفسیر model به global risk و تغییرات global equity-market volatility متصل است.

## Risk and implementation boundary

کاربرد این شواهد برای [[Foreign Exchange]] مستلزم تعریف currency pair، convention نرخ، forward/spot، hedge horizon، funding currency، counterparty، margin و transaction cost است. تفاوت نرخ به‌تنهایی expected profit یا hedge نیست؛ capital controls، convertibility، liquidity و بحران می‌توانند implementation را تغییر دهند. برای سایر asset classها، evidence و construction جدا لازم است.

## Portfolio relevance

Carry می‌تواند با [[Currency Risk]]، [[Interest-Rate Risk]]، funding liquidity و [[Tail Risk]] هم‌بسته باشد؛ بنابراین attribution باید exposureهای macro و liquidity را جدا کند. فرض «diversifying» یا «defensive» بودن بدون data و scenario test مجاز نیست.

## Open questions

- آیا currency carry پس از cost، funding، margin و constraintهای universe هدف پایدار می‌ماند؟
- در چه shockهایی correlation carry با equity/liquidity risk تغییر می‌کند؟
- کدام تعریف carry برای fixed income، commodities یا options به یک dataset و قرارداد مشخص قابل‌پیاده‌سازی است؟

## Sources

`SRC-118` در [[Source Ledger]]؛ فقط evidence currency-carry و model مطالعه را پشتیبانی می‌کند. status کلی این note تا افزودن evidence جداگانه برای carryهای غیرارزی `unverified` است.
