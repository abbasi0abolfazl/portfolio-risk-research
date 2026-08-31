---
type: commercial-idea
domain: commercial-intelligence
sources: [SRC-003, SRC-035]
status: observation
maturity: seed
importance: medium
confidence: low
created: 2026-08-23
updated: 2026-08-23
problem: کاربران می‌خواهند بدانند شوک oil, rates, FX یا inflation چه اثری بر پرتفوی دارد.
customer: advisors, family offices, asset managers
buyer: CIO, advisor-platform lead
user: portfolio manager, client-facing advisor
market: unverified
solution: scenario library + custom shocks + contribution decomposition
existing_competitors: []
differentiation: explainable asset-to-portfolio chain and localized scenarios
data_requirements: [holdings, factor sensitivities, scenario assumptions]
technical_complexity: medium
regulatory_complexity: medium
monetization: subscription/API
business_model: B2B SaaS
distribution: advisor workflows
moat: scenario calibration and domain templates
risks: [false precision, model uncertainty, user interpretation]
mvp: 10 reusable scenarios and downloadable impact report
validation_method: usability tests with analysts
research_questions: [[Question 13 - Scenario Tool Usefulness]]
verification_status: unverified
---

# Scenario Analysis Platform

## Problem

فرضیه این است که users می‌خواهند اثر شوک oil/rates/FX/inflation را بر portfolio ببینند؛ تصمیمی که واقعاً تغییر می‌کند هنوز ثبت نشده است.

## Customer and buyer

advisor، family office و asset manager candidate هستند؛ CIO یا advisor-platform lead buyer فرضی است.

## Current solution

spreadsheet/report موجود و محدودیت‌های آن باید در usability test ثبت شود.

## Proposed solution

scenario library، custom shock و contribution decomposition که chain `scenario → factor → asset → portfolio` را نشان دهد.

## Why now

وجود stress/scenario practice، امکان ساخت prototype را نشان می‌دهد؛ به‌تنهایی product demand را ثابت نمی‌کند.

## Technology and data

holdings، factor sensitivities، scenario assumptions و versioned outputs نیاز است؛ assumption به‌صورت range نشان داده می‌شود، نه forecast قطعی.

## Business model

subscription/API یک فرض است.

## MVP

ده scenario reusable و impact report قابل‌دانلود.

## Validation

usability test با analyst و ثبت decision/feedback در evidence log.

## Risks and unknowns

false precision، model uncertainty و برداشت نادرست user unresolved هستند.

## Research questions

[[Question 13 - Scenario Tool Usefulness]]

## Sources

`SRC-003` و `SRC-035` به ترتیب زمینهٔ risk/stress و اهمیت cost/implementation را می‌دهند؛ آن‌ها usefulness یا demand platform را اثبات نمی‌کنند.
