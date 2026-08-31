---
type: concept
domain: machine-learning
maturity: seed
importance: high
confidence: medium
created: 2026-08-23
updated: 2026-08-23
aliases: [Uncertainty-Aware Models]
tags: [machine-learning, model-risk]
sources: [SRC-067]
related: [[Model Risk]], [[Estimation Risk]], [[Machine Learning MOC]], [[Portfolio Risk Engine]]
verification_status: unverified
---

# Uncertainty-Aware Models

SRC-067 distinction میان epistemic (model) و aleatoric (observation) uncertainty را در یک setting vision بررسی می‌کند. در portfolio research، uncertainty estimate به‌تنهایی signal، forecast reliability یا تصمیم تخصیص را تأیید نمی‌کند و باید با calibration و out-of-sample evaluation سنجیده شود.

Paper note: [[Kendall Gal 2017 - Bayesian Deep Learning Uncertainty]].

مدل‌هایی که uncertainty در data، parameters یا predictions را نمایش می‌دهند؛ calibration، distribution shift، aleatoric/epistemic distinction و decision loss باید بررسی شوند. confidence interval ظاهری به‌تنهایی uncertainty واقعی را تضمین نمی‌کند.
