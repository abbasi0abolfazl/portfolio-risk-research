---
type: concept
domain: quantitative-finance
maturity: developing
importance: medium
confidence: medium
created: 2026-08-23
updated: 2026-08-23
aliases: [Network Theory]
tags: [quant, networks, systemic-risk]
sources: [SRC-119]
related: [[Systemic Risk]], [[Contagion]], [[Graph Neural Networks]], [[Counterparty Risk]], [[Factor Crowding]]
verification_status: unverified
---

# Network Theory

## Definition

Network Theory ساختار node/edge را برای نمایش exposure، counterparty، ownership یا information connection مدل می‌کند. node ممکن است institution، instrument یا investor و edge ممکن است claim، flow، ownership یا dependency باشد؛ این انتخاب، interpretation را تعیین می‌کند. centrality یا density یک description است و به‌تنهایی evidence علیِ contagion یا importance نیست.

## Financial-network evidence

`SRC-119` شبکهٔ interbank liabilities و contagionِ counterparty risk را مدل می‌کند. نتیجهٔ اصلی مدل، robust-yet-fragile بودن interconnection است: شبکهٔ متراکم‌تر تحت shockهای کوچک می‌تواند تحمل‌پذیرتر باشد، اما با shock بزرگ‌تر یا تعداد بیشتری نهاد آسیب‌دیده، همان interconnection می‌تواند propagation را تشدید کند. این نتیجه برای structure/assumptions آن model است، نه قانون عمومی دربارهٔ هر network مالی.

## Portfolio and risk application

برای [[Systemic Risk]]، [[Contagion]]، [[Counterparty Risk]] و [[Factor Crowding]]، network representation می‌تواند common exposure یا مسیر propagation را آشکار کند. برای portfolio، باید مشخص شود edge بر اساس holdings، issuer، collateral، funding یا return dependence ساخته شده و در چه as-of dateی معتبر است. correlation matrix به‌تنهایی جای شبکهٔ قراردادی یا exposure-level را نمی‌گیرد.

## Data and model risk

- missing/private links، netting، maturity، collateral و directionality می‌توانند نتیجه را تغییر دهند.
- network snapshot ممکن است dynamics، fire sale، market liquidity یا policy response را حذف کند.
- graph metric بدون baseline، shock scenario و falsifier، فقط visualization است.
- infer کردن causality از observed connectedness نیازمند design جداگانه است.

## Open questions

- کدام data model حداقل برای بازسازی networkِ قابل‌ممیزی لازم است؟
- sensitivity نتیجه به missing edges و timing چیست؟
- آیا centrality/exposure metric در out-of-sample، propagation یا loss را بهتر از benchmark پیش‌بینی می‌کند؟

## Sources

`SRC-119` در [[Source Ledger]]؛ evidence آن interbank model است. کاربرد برای ownership، information یا ایران هنوز نیازمند data و evidence جداگانه است.
