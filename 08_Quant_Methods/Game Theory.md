---
type: concept
domain: quantitative-finance
subdomain: game theory
maturity: developing
importance: low
confidence: medium
created: 2026-08-23
updated: 2026-08-23
aliases: [Strategic Interaction]
tags: [game-theory, markets]
sources: [SRC-047]
related: [[Market Microstructure MOC]], [[Market Makers]], [[Adverse Selection]], [[Network Theory]]
verification_status: verified
---

# Game Theory

## Definition

Game Theory زبان مدل‌سازیِ تصمیم‌هایی است که payoff هر بازیگر به actionهای دیگران وابسته است. specification حداقل باید playerها، action set، information structure، payoff، timing و مفهوم solution/equilibrium را مشخص کند. [[Expected Utility Theory]] می‌تواند در تعریف payoff تحت risk به کار رود، اما game-theoretic model به‌تنهایی رفتار واقعی را پیش‌بینی یا تأیید نمی‌کند.

## Portfolio and market applications

در portfolio/risk، این چارچوب می‌تواند برای auction/issuance، رقابت بر سر liquidity، strategic execution، رفتار [[Market Makers]]، fire-sale interaction یا response به margin/funding constraint به کار رود. هر کاربرد نیازمند مدل اختصاصی و داده است: market microstructure امروز با بازی سادهٔ complete-information یکسان نیست.

## Modelling controls

- اطلاعات کامل/ناقص، common knowledge و belief update باید صریح باشد.
- payoff باید transaction cost، inventory، default، funding و regulatory constraintهای واقعیِ دامنه را مشخص کند.
- equilibrium ممکن است چندگانه، ناپایدار یا محاسبه‌ناپذیر باشد؛ انتخاب equilibrium باید توجیه شود.
- calibration و validation باید پیش‌بینی‌های مدل را از post-hoc narrative جدا کند.

## Boundary

`SRC-047` foundation axiomatic و نظریِ بازی/utility را پشتیبانی می‌کند، نه ادعای empirical دربارهٔ execution، manipulation، liquidity یا بازار ایران. برای کاربرد در [[Market Microstructure MOC]] باید به مدل/شواهد مشخص متصل شود.

## Open questions

- کدام information structure با دادهٔ order-level یا dealer-level قابل‌آزمون است؟
- آیا equilibrium انتخاب‌شده با هزینهٔ اجرا و رفتار بحران سازگار است؟
- کدام constraintهای نهادی، نتیجهٔ بازی را نسبت به مدل پایه تغییر می‌دهند؟

## Sources

`SRC-047` در [[Source Ledger]]؛ منبع بنیانی، نه evidence رفتار بازار معاصر.
