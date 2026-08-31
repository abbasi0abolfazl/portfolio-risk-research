---
type: concept
domain: portfolio-management
maturity: developing
importance: high
confidence: medium
created: 2026-08-23
updated: 2026-08-23
aliases: [Robo Advisory, Robo Adviser, Automated Investment Advice]
tags: [portfolio, fintech, advice, automation, compliance]
sources: [SRC-108, SRC-109]
related: [[Investment Objectives]], [[Goal-Based Investing]], [[Portfolio Rebalancing]], [[Portfolio Monitoring]], [[Risk Management MOC]], [[AI Investment Copilot]], [[Commercial Discovery Protocol]], [[Iran Regulatory Perimeter]]
verification_status: unverified
---

# Robo-Advisory

## Definition

robo-advisory به ارائهٔ advisory service یا اجرای خودکار سرمایه‌گذاری با software/algorithm و تعامل انسانی محدود یا مکمل اشاره دارد. آن را نباید با dashboard، calculator یا صرفاً execution tool یکسان گرفت؛ scope دقیق سرویس باید افشا شود.

## System chain

`Client objective/risk information → suitability logic → portfolio/constraint engine → disclosure/consent → execution/rebalance → monitoring/exceptions → compliance/audit trail`.

## Evidence and regulatory boundary

`SRC-108` در زمینهٔ Advisers Act آمریکا بر شفافیت disclosure، دریافت information برای suitability و compliance program تأکید دارد. `SRC-109` از مشاهده‌های examination دربارهٔ questionnaire، conflict و operation گزارش می‌دهد. این‌ها یک checklist فراسرزمینی یا مجوز برای عرضهٔ محلی نیستند؛ [[Iran Regulatory Perimeter]] هنوز unverified است.

## Portfolio and model risk

objective/risk questionnaire، missing liabilities/tax data، market-data freshness، model change، rebalancing trigger، client communication و human escalation می‌توانند outcome را تغییر دهند. automation، suitability، loss avoidance یا advice quality را تضمین نمی‌کند.

## Commercial boundary

فرصت product فقط پس از تعیین segment، jurisdiction، data/consent، liability boundary و evidence customer قابل‌بررسی است. [[AI Investment Copilot]] یا یک risk API به‌خودی‌خود robo-adviser نیستند مگر scope advice/execution روشن و قانونی داشته باشند.

## Open question

حداقل input، explainability، monitoring و human-override لازم برای یک workflow مشخص چیست، و کدام بخش آن در jurisdiction هدف مجاز و قابل‌اعتبارسنجی است؟
