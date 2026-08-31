---
type: metric
domain: risk-management
maturity: seed
importance: high
confidence: high
created: 2026-08-23
updated: 2026-08-23
aliases: [ES, CVaR, Expected Shortfall]
tags: [risk, tail-risk]
sources: [SRC-019]
related: [[Tail Risk]], [[Value at Risk]], [[Stress Testing]]
verification_status: verified
---

# Expected Shortfall

## تعریف

میانگین زیان شرطی در بدترین بخش توزیع، پس از یک quantile انتخاب‌شده. برخلاف VaR، درباره شدت زیان فراتر از آستانه اطلاعات می‌دهد.

## احتیاط

با tail sample کم، regime dependence و مدل liquidity حساس است. تعریف horizon، confidence، P&L و روش backtest باید روشن باشد.
