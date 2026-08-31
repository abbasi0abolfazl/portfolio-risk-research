---
type: concept
domain: factor-investing
maturity: developing
importance: medium
confidence: medium
created: 2026-08-23
updated: 2026-08-23
aliases: [Liquidity Factor]
tags: [factor, liquidity]
sources: [SRC-113]
related: [[Liquidity Risk]], [[Market Impact]], [[Factor Investing MOC]], [[Transaction Costs]]
verification_status: unverified
---

# Liquidity Factor

## Definition

Liquidity exposure به حساسیت بازده یا هزینهٔ اجرای دارایی نسبت به شرایط معامله اشاره دارد؛ spread، turnover و price impact proxyهای متفاوتی‌اند و قابل‌جایگزینیِ خودکار نیستند. «Liquidity Factor» در این vault یک shorthand برای exposure/risk قابل‌مدل‌سازی است، نه یک strategy یا premium تضمین‌شده.

## Model evidence

در liquidity-adjusted CAPMِ Acharya و Pedersen، required return یک ورقه به expected illiquidity و covarianceهای بازده/نقدشوندگی آن با market return و market liquidity وابسته است. مقاله همچنین اثر شوک منفیِ پایدار در liquidity را در چارچوب مدل بر contemporaneous return و expected return بعدی بررسی می‌کند. این‌ها نتایج مدل و آزمون‌های همان مقاله‌اند، نه قانون اجرای همهٔ assetها.

## Portfolio and implementation relevance

در portfolio construction، liquidity باید هم در cost و هم در risk دیده شود: یک signal با gross return بالا ممکن است پس از spread، market impact، capacity و unwind risk قابل‌سرمایه‌گذاری نباشد. [[Liquidity Risk]]، [[Market Impact]] و [[Transaction Costs]] measurementهای متفاوتی را پوشش می‌دهند؛ انتخاب proxy باید به venue، horizon، order size و data availability متصل باشد.

## Limitations

- liquidity یک attribute چندبعدی است و proxyهای آن در بازارها/زمان‌های مختلف رفتار یکسان ندارند.
- مدل به assumptions equilibrium و تعریف liquidity خود متکی است؛ model fit یا causal mechanism برای ایران یا هر universe دیگری از آن نتیجه نمی‌شود.
- backtest factor بدون data lineage، corporate actions، هزینهٔ واقعی و capacity، evidenceِ performance نیست.

## Open question

برای یک universe قابل‌معامله، کدام proxy liquidity با هزینهٔ realized و رفتار crisis هم‌راستاتر است؟ پاسخ به manifest داده و protocol out-of-sample نیاز دارد.

## Sources

`SRC-113` در [[Source Ledger]]؛ منبع، foundation نظری/تجربیِ مشخصی برای liquidity risk است و alpha یا premium جهان‌شمول را اثبات نمی‌کند.
