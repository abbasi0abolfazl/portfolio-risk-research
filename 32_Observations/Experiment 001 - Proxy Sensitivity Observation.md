---
type: observation
domain: asset-allocation
maturity: developing
importance: medium
confidence: medium
created: 2026-08-23
updated: 2026-08-23
aliases: [Experiment 001 Proxy Sensitivity]
tags: [observation, experiment, sensitivity, allocation]
sources: [SRC-011, SRC-014, SRC-015, SRC-035]
related: [[Experiment 001 - Allocation Robustness]], [[Question 01 - Covariance Stability]], [[Question 02 - HRP Robustness]], [[MVO vs Risk Parity]], [[Risk Parity]], [[HRP]], [[Mean-Variance Optimization]], [[Research Backlog]]
verification_status: unverified
---

# Experiment 001 - Proxy Sensitivity Observation

## Artifact basis

این observation فقط بر artifactهای hashدارِ `22_Experiments/results/` تکیه دارد: French 10/30 industry proxyها، window=252، rebalance=21 روز و سه baseline. `SRC-011` provenance library، `SRC-014`/`SRC-015` context ابزارها و `SRC-035` rationale هزینهٔ اجرا را پوشش می‌دهند. proxyها commercially licensed/investable نیستند؛ بنابراین نتیجه evidence سرمایه‌گذاری یا محصول نیست.

## Observation

در 30-industry proxy با cost=10bps، Sharpe zero-Rf محاسبه‌شده برای MVO `0.736` و برای risk parity `0.653` است؛ با cost=50bps همان artifactها به‌ترتیب `0.593` و `0.641` را گزارش می‌کنند. در 10-industry baseline نیز MVO turnover بسیار بیش‌تری از HRP/risk parity دارد. پس ranking در این setup به universe و cost assumption حساس است.

## Decision

هیچ methodی به‌عنوان preferred یا production candidate ارتقا پیدا نمی‌کند. خروجی فقط این تصمیم پژوهشی را پشتیبانی می‌کند: protocol باید cost calibration، investable universe، corporate-action/calendar lineage و estimator scope را پیش از هر claim مقایسه‌ای کامل کند.

## Falsifier and next test

اگر dataset واجد شرایط و cost model calibrated، ranking و sensitivity متفاوتی نشان دهد، این observation جایگزین می‌شود. criterion بعدی، پایداریِ ازپیش‌تعریف‌شده در windows/regimes/universes است—not بالاترین Sharpe منفرد.
