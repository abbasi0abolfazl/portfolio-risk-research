---
type: research-question
domain: commercial-intelligence
maturity: developing
importance: high
confidence: medium
created: 2026-08-23
updated: 2026-08-23
aliases: [Commercial Discovery Protocol]
tags: [commercial, validation, interviews]
sources: []
evidence_required: false
related: [[Commercial Opportunities MOC]], [[Commercial Idea Scoring]], [[Automated Risk Monitoring]], [[Scenario Analysis Platform]], [[Portfolio Analytics API]], [[Iran Portfolio Risk Infrastructure]]
verification_status: unverified
---
# Commercial Discovery Protocol

## Scope and guardrails

هدف، کشف workflow و willingness-to-pay است، نه گرفتن investment advice یا انتقال holdings حساس. consent، anonymization و عدم ثبت دادهٔ شخصی/محرمانه الزامی است.

## Sampling

برای هر hypothesis حداقل ۱۰ گفت‌وگو با نقش‌های buyer و user جداگانه: asset manager، advisor، broker یا family-office؛ segment، jurisdiction و اندازهٔ سازمان باید در log ثبت شود.

## Interview prompts

1. آخرین باری که concentration/drawdown/scenario را بررسی کردید چه trigger و workflowی داشت؟
2. داده و گزارش از کجا آمد و چه مرحله‌ای کند یا غیرقابل‌اعتماد بود؟
3. چه کسی مالک مسئله و چه کسی خریدار راه‌حل است؟
4. جایگزین فعلی، هزینه و limitation آن چیست؟
5. اگر یک report/manual service در هفتهٔ بعد تحویل شود، کدام تصمیم را تغییر می‌دهد؟
6. چه شرط امنیتی، licensing یا regulatory مانع استفاده است؟
7. چه evidenceای برای پرداخت یا ادامهٔ pilot لازم است؟

## Evidence log

تمام evidenceهای واقعی در [[Commercial Evidence Log]] ثبت می‌شوند؛ این log در ابتدا عمداً بدون entry است. برای vault دیگری می‌توان از [[Commercial-Evidence-Log]] استفاده کرد. `Signal` باید یکی از `confirmed`, `contradicted`, `ambiguous` باشد. نام، شرکت و holdings در vault ثبت نمی‌شوند مگر با اجازهٔ روشن و نیاز پژوهشی.

## Decision gates

- Discovery complete: حداقل ۱۰ گفت‌وگو و دست‌کم سه workflow قابل‌مقایسه.
- Problem evidence: حداقل پنج signal `confirmed` از segment تعریف‌شده، نه صرفاً علاقهٔ کلی.
- Concierge pilot: یک مشتری رضایت دهد input کمینه و outcome قابل‌سنجش را تعریف کند.
- Build/no-build: فقط پس از ثبت data license، owner، liability boundary و معیار موفقیت pilot.

در validator، status `hypothesis` حداقل یک entry و status `validated` حداقل پنج signal `confirmed` به‌علاوه یک `PILOT-*` confirmed می‌خواهد. این gate جایگزین قضاوت حقوقی، ethics review یا تناسب sample نیست.

## Connection to ideas

اولویت اجرای اولیه از [[Commercial Idea Scoring]] می‌آید، اما هر idea فقط با evidence log می‌تواند از `observation` به `hypothesis` تغییر status دهد. پیش از هر تغییر status، `python3 00_System/scripts/validate_commercial_evidence.py .` را اجرا کنید.
