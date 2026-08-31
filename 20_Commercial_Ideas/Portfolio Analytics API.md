---
type: commercial-idea
domain: commercial-intelligence
sources: [SRC-004, SRC-005, SRC-006, SRC-007, SRC-008, SRC-009, SRC-093]
status: observation
maturity: seed
importance: high
confidence: low
created: 2026-08-23
updated: 2026-08-23
problem: تیم‌های مالی برای risk/attribution/scenario به engine و داده استاندارد نیاز دارند.
customer: brokers, asset managers, fintechs, advisors
buyer: CTO, Head of Risk, Product Lead
user: analyst, portfolio manager, advisor
market: global capability; local gap unverified
solution: API برای portfolio risk, factor exposure, ES, stress و optimization با provenance
existing_competitors: []
differentiation: explainable, auditable, modular, Persian/Iran-localized
data_requirements: [prices, positions, corporate actions, rates, FX, metadata]
technical_complexity: high
regulatory_complexity: high
monetization: subscription + usage-based API + enterprise
business_model: B2B SaaS/API
distribution: design partners and broker integrations
moat: validated data normalization, audit trail, workflow integration
risks: [data licensing, liability, model risk, distribution]
mvp: CSV/REST ingestion, volatility/correlation, drawdown, ES, scenario templates, report export
validation_method: 10 interviews + concierge analysis on anonymized portfolios
research_questions: [[Question 10 - Analytics API Demand]]
verification_status: unverified
---

# Portfolio Analytics API

## Problem

فرضیه این است که تیم‌های مالی به risk/attribution/scenario engine با data استاندارد و provenance نیاز دارند. severity، frequency و willingness-to-pay هنوز evidence مشتری ندارند.

## Customer and buyer

segmentهای candidate شامل broker، asset manager، fintech و advisor هستند؛ buyer و user ثبت‌شده در frontmatter فقط فرضیهٔ segment است.

## Current solution

workflow/ابزار فعلی هر segment هنوز با interview ثبت نشده است. صفحات product جهانی فقط capability عرضه را نشان می‌دهند، نه workaround مشتری محلی.

## Proposed solution

`Market Data → Normalization → Portfolio Engine → Risk Engine → Scenario Engine → API → Dashboard/AI Copilot`.

## Why now

وجود platformهای جهانی و نیاز معماری به data lineage یک hypothesis برای بررسی API است، نه اثبات market gap.

## Technology and data

prices، positions، corporate actions، rates، FX و metadata باید versioned و lineage-aware باشند؛ source/license/investability یک stop condition است.

## Business model

subscription، usage-based API و enterprise contract فقط گزینه‌های monetization برای آزمون‌اند.

## MVP

CSV/REST ingestion، volatility/correlation، drawdown، ES، scenario template و report export؛ معیار اولیه، reproducibility و workflow saving است.

## Validation

ده گفت‌وگو و concierge analysis رضایت‌مند طبق [[Commercial Discovery Protocol]]؛ بدون entry در [[Commercial Evidence Log]] status از observation تغییر نمی‌کند.

## Risks and unknowns

data license، liability، model risk، integration و distribution هنوز unresolved هستند.

## Research questions

[[Question 10 - Analytics API Demand]]

## Sources

`SRC-004` تا `SRC-009` فقط وجودِ capabilityهای عمومیِ providerهای تثبیت‌شده و `SRC-093` اصول data lineage/reporting را پشتیبانی می‌کنند. آن‌ها demand، pricing، differentiation، امکان‌پذیری محلی یا تناسب API پیشنهادی را اثبات نمی‌کنند.
