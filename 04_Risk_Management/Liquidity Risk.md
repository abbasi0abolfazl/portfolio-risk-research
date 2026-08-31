---
type: concept
domain: risk-management
subdomain: liquidity-risk
maturity: developing
importance: high
confidence: high
created: 2026-08-23
updated: 2026-08-23
aliases: [Liquidity Risk]
tags: [risk, liquidity]
sources: [SRC-018, SRC-019, SRC-121]
related: [[Market Impact]], [[Transaction Costs]], [[Liquidity-Adjusted Risk]], [[Stress Testing]], [[Funding Liquidity]], [[Market Liquidity]], [[Liquidity Spirals]]
verification_status: verified
---

# Liquidity Risk

## تعریف

ریسک ناتوانی در معامله/تأمین مالی به‌موقع با هزینه قابل‌قبول، یا مجبورشدن به فروش در قیمت نامطلوب.

## دو بعد

market liquidity (depth, spread, impact) و funding liquidity (cash/margin/financing). SRC-121 یک سازوکار نظری برای تقویت متقابل آن‌ها در شرایط مشخص معرفی می‌کند؛ مشاهده یا شدت این بازخورد باید برای هر بازار/پرتفوی جداگانه سنجیده شود.

## Regulatory anchor

Basel LCR resilience را با stockی از HQLA در برابر ۳۰ روز liquidity stress توضیح می‌دهد؛ این benchmark بانکی است و نباید بدون adaptation به هر پرتفوی تعمیم داده شود.

## Portfolio application

liquidity budget، liquidation horizon، cash buffer، redemption stress و cost-aware rebalancing باید کنار volatility و ES دیده شوند.
