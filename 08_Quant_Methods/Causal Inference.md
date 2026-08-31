---
type: concept
domain: quantitative-finance
maturity: seed
importance: high
confidence: medium
created: 2026-08-23
updated: 2026-08-23
aliases: [Causal Inference]
tags: [quant, research, causal]
sources: [SRC-062]
related: [[Investor Attention]], [[Factor Investing MOC]], [[Regime Switching]], [[Model Risk]]
verification_status: verified
---

# Causal Inference

## Scope

چارچوبی برای سؤال‌های intervention-based و مقایسهٔ potential outcomes. SRC-062 روش‌هایی مانند randomized design، matching، propensity score و instrumental variables را با assumptionsشان توضیح می‌دهد.

## Boundary in finance

association در return یا factor exposure به‌تنهایی causal effect نیست. در کاربرد سرمایه‌گذاری باید treatment، identification، counterfactual، data timing و sensitivity به unobservables مشخص باشند.

Reading path: [[Causal Inference - Imbens Rubin]].

روش‌هایی برای تمایز association از causal effect با توجه به treatment، outcome، confounding، selection و time. در investment research، backtest یا regression descriptive به‌تنهایی causal evidence نیست؛ DAG، identification strategy، placebo و sensitivity لازم‌اند.
