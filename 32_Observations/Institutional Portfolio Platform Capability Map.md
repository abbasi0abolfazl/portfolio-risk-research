---
type: observation
domain: commercial-intelligence
maturity: developing
importance: high
confidence: medium
created: 2026-08-23
updated: 2026-08-23
aliases: [Institutional Platform Capability Map]
tags: [observation, commercial-intelligence, portfolio-analytics, product-research]
sources: [SRC-004, SRC-005, SRC-006, SRC-007, SRC-008, SRC-009, SRC-010, SRC-093]
related: [[Aladdin Risk]], [[Barra PortfolioManager]], [[Bloomberg PORT]], [[FactSet Portfolio Analytics]], [[Morningstar Direct]], [[Portfolio Analytics API]], [[Automated Risk Monitoring]], [[Scenario Analysis Platform]], [[Commercial Opportunities MOC]], [[Question 10 - Analytics API Demand]], [[Question 11 - Risk Monitoring Value]]
verification_status: verified
---

# Institutional Portfolio Platform Capability Map

## Observation

صفحات رسمیِ عرضه‌کنندگان بررسی‌شده، ترکیبی از داده/holdings، analytics ریسک و عملکرد، attribution، scenario یا what-if، construction/optimization، reporting و در برخی نمونه‌ها API یا workflow governance را توصیف می‌کنند. این یک نقشهٔ عرضهٔ capability است، نه evidence تقاضا، قیمت، کیفیت اجرا، سهم بازار، یا نبود قابلیت مشابه در ایران.

## Capability map

| Capability layer | Public examples | Evidence boundary |
|---|---|---|
| Position, holdings and data workflow | [[Aladdin Risk]]، [[Barra PortfolioManager]]، [[FactSet Portfolio Analytics]]، [[Morningstar Direct]] | منبع‌ها data integration/loading یا holdings را توصیف می‌کنند؛ completeness، licence و quality هر dataset نامعلوم است. |
| Risk, exposure and attribution | [[Aladdin Risk]]، [[Barra PortfolioManager]]، [[Bloomberg PORT]]، [[FactSet Portfolio Analytics]] | صفحات provider capability را شرح می‌دهند؛ accuracy، calibration و performance مستقل اثبات نشده است. |
| Scenario, stress and what-if | [[Aladdin Risk]]، [[Barra PortfolioManager]]، [[Bloomberg PORT]]، [[Morningstar Direct]] | وجود feature عرضه‌شده ثبت است؛ scenario design و تصمیم‌پذیری مشتری اثبات نشده است. |
| Construction, optimization and backtest | [[Aladdin Risk]]، [[Barra PortfolioManager]]، [[Bloomberg PORT]]، [[Morningstar Direct]] | public feature description؛ methodology، constraints و نتایج عملی نیازمند بررسی جداست. |
| Reporting, API and governed workflow | [[Aladdin Risk]]، [[Barra PortfolioManager]]، [[Bloomberg PORT]]، [[FactSet Portfolio Analytics]] | API/workflow یا reporting در برخی صفحات توصیف شده؛ SLA، security، integration effort و pricing عمومی نیست. |

## Inference for product discovery

الگوی حداقلیِ قابل‌استنباط برای محصول enterprise این است: `versioned data → analytics/model → scenario/construction → report or API → review/governance`. این یک فرضیهٔ معماری برای [[Portfolio Analytics API]] و [[Automated Risk Monitoring]] است؛ نباید به "market gap"، willingness-to-pay یا امکان عرضهٔ محلی تبدیل شود مگر با evidence رضایت‌مند در [[Commercial Evidence Log]].

## Questions raised

- کدام capability در workflow واقعیِ هر segment بیشترین زمان یا خطا را ایجاد می‌کند؟ [[Question 10 - Analytics API Demand]]
- کدام alert به اقدام منتهی می‌شود و false-positive قابل‌قبولش چیست؟ [[Question 11 - Risk Monitoring Value]]
- برای هر layer، licence داده، model governance، liability و local regulation چه gateهایی ایجاد می‌کنند؟

## Sources

`SRC-004` تا `SRC-010` صفحات رسمی محصول‌اند؛ `SRC-093` اصول governance/data aggregation را ارائه می‌کند. هیچ‌یک evidence مشتری، pricing، benchmark مستقل، قابلیت دسترسی در ایران یا برتری محصولی نیست.
