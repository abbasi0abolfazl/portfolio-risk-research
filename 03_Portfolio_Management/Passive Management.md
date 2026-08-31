---
type: concept
domain: portfolio-management
maturity: developing
importance: high
confidence: medium
created: 2026-08-23
updated: 2026-08-23
aliases: [Index Management, Index Investing]
tags: [portfolio, passive, indexing, implementation]
sources: [SRC-101]
related: [[Active Management]], [[ETFs]], [[Tracking Error]], [[Portfolio Rebalancing]], [[Transaction Costs]], [[Vanguard]], [[Portfolio Constraints]]
verification_status: unverified
---

# Passive Management

## Definition

passive management به‌دنبال دنبال‌کردن یک benchmark یا rule-set تعریف‌شده است، نه انتخاب فعالانهٔ مداوم برای پیشی‌گرفتن از آن. vehicle می‌تواند mutual fund، ETF یا mandate جداگانه باشد؛ «passive» به معنی بی‌هزینه، بی‌ریسک یا بدون تصمیم اجرایی نیست.

## Implementation chain

`Benchmark rules → eligible securities → replication/optimization → corporate actions/rebalance → trading/liquidity → tracking-error and cost monitoring`.

`SRC-101` این زنجیره را در positioning Vanguard با اشاره به replication/optimization، liquidity sourcing و trading نشان می‌دهد. این page، evidence مستقلی برای برتری passive، هزینهٔ واقعی یک vehicle یا tracking quality در هر بازار نیست.

## Portfolio and risk relevance

نتیجهٔ portfolio به benchmark construction، fees، tax، cash drag، securities lending، market access، corporate actions و اجرای rebalance وابسته است. بنابراین [[Tracking Error]] و [[Transaction Costs]] بخشی از definition عملیاتی‌اند، نه فقط metricهای بعدی.

## Debate and open question

[[Active Management]] و passive management را نباید فقط با return خام مقایسه کرد؛ mandate، cost، capacity، risk exposure، tax و benchmark باید یکسان‌سازی شوند. در بازارهای محلی، data/corporate-action lineage و investability پیش از ساخت vehicle یا product لازم است.
