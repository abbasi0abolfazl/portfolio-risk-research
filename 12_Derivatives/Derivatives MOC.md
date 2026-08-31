---
type: concept
domain: derivatives
maturity: developing
importance: high
confidence: medium
created: 2026-08-23
updated: 2026-08-23
aliases: [Derivatives]
tags: [moc, hedging]
sources: [SRC-016, SRC-019]
related: [[Counterparty Risk]], [[Hedging]], [[Options]], [[Futures]], [[CVA]], [[Portfolio Insurance]]
verification_status: verified
---

# Derivatives MOC

## Navigation

[[Options]] · [[Futures]] · [[Forwards]] · [[Swaps]] · [[CDS]] · [[Delta Hedging]] · [[Duration Hedging]] · [[Tail Hedging]] · [[Counterparty Risk]] · [[CVA]]

## Key Literature & Models

- Books: [[Options Futures and Other Derivatives - Hull]]
- Foundational Papers: [[Black Scholes 1973 - Pricing of Options]]

## Risk chain

`Underlying exposure → hedge instrument → sensitivities/basis → margin/collateral → counterparty/liquidity → residual risk`.

## Implementation candidates

[[QuantLib]] برای مدل‌سازی/valuation نامزد است؛ انتخاب production فقط پس از validation و data-convention review مجاز است.
