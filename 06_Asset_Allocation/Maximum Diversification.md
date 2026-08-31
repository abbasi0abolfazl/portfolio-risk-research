---
type: method
domain: asset-allocation
maturity: seed
importance: medium
confidence: medium
created: 2026-08-23
updated: 2026-08-23
aliases: [Maximum Diversification]
tags: [allocation, optimization]
sources: [SRC-104]
related: [[Asset Allocation]], [[Covariance Matrix]], [[Risk Parity]], [[Correlation Breakdown]]
verification_status: unverified
---

# Maximum Diversification

## Definition

هدف method، بیشینه‌سازی diversification ratio است: نسبتِ میانگین volatilityهای اجزا با وزن portfolio به volatility خود portfolio. `SRC-104` این معیار را در چارچوب portfolio construction بررسی می‌کند؛ این objective با برابرکردن وزن یا بازده مورد انتظار یکی نیست.

## Inputs and assumptions

volatility vector، covariance matrix، universe، long/short/leverage constraints، rebalance و cost model همگی نتیجه را تغییر می‌دهند. اگر covariance/volatility ناپایدار باشد، diversification ratio برآوردی نیز می‌تواند ناپایدار باشد؛ [[Shrinkage Estimation]] و [[Dynamic Covariance]] گزینه‌های پژوهشی‌اند، نه تضمین اصلاح.

## Portfolio and risk boundary

ratio بالاتر لزوماً tail diversification، liquidity diversification یا resilience در regime change را ثابت نمی‌کند. concentration در common factor، currency، collateral یا implementation می‌تواند خارج از این objective باقی بماند؛ بنابراین باید با [[Stress Testing]]، turnover و constraints گزارش شود.

## Comparison question

مقایسه با [[Risk Parity]]، [[Minimum Variance]] و MVO فقط با universe، exposure، leverage، cost و out-of-sample protocol یکسان معتبر است. `SRC-104` evidence عملکرد قابل‌تعمیم یا recommendation برای این vault فراهم نمی‌کند.
