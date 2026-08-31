---
type: concept
domain: market-microstructure
maturity: developing
importance: high
confidence: high
created: 2026-08-23
updated: 2026-08-23
aliases: [Transaction Costs]
tags: [implementation]
sources: [SRC-035]
related: [[Portfolio Optimization]], [[Turnover]], [[Market Impact]], [[Liquidity Risk]], [[Portfolio Rebalancing]]
verification_status: verified
---

# Transaction Costs

## اجزا

commission، bid-ask spread، market impact، slippage، financing، taxes و operational cost. هزینه واقعی strategy باید با timing و liquidity context اندازه‌گیری شود.

## اثر بر پژوهش

cost model ضعیف می‌تواند factor، optimizer یا rebalance را بیش‌برآورد کند. بنابراین هر backtest باید assumptions و sensitivity cost را ثبت کند.
