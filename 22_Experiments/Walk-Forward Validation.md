---
type: method
domain: experiments
maturity: developing
importance: high
confidence: high
created: 2026-08-23
updated: 2026-08-23
aliases: [Walk-Forward Validation]
tags: [experiment, validation]
sources: [SRC-039]
related: [[Backtesting]], [[Experiment 001 - Allocation Robustness]], [[Model Risk]], [[Regime Switching]]
verification_status: verified
---

# Walk-Forward Validation

فرایند rolling/expanding که در هر زمان فقط از گذشته برای fit و از آینده نزدیک برای evaluation استفاده می‌کند. window، rebalance، retraining، data revision، leakage، embargo و cost باید config و log شوند.
