---
type: observation
domain: system
maturity: developing
importance: high
confidence: high
created: 2026-08-23
updated: 2026-08-31
aliases: [Scope Audit]
tags: [system, audit, roadmap]
sources: []
related: [[Research State]], [[Knowledge Gaps]], [[Evidence Debt]], [[Research Backlog]], [[Graph Health]]
verification_status: verified
---
# Scope Audit

این audit ساختار و evidence metadata را می‌سنجد، نه صحت همهٔ ادعاهای مالی.

| Requirement group | Current evidence | Status | Remaining proof needed |
|---|---|---|---|
| Expanded taxonomy | `taxonomy_coverage.py`: 139/139 | structurally complete | source/maturity برای seedها |
| Vault architecture | `scope_inventory.py`: همهٔ پوشه‌های specification و 12 MOC هسته حاضرند | structurally complete | عمق و کیفیت محتوا در هر شاخه |
| Question graph | `scope_inventory.py`: حداقل 30 seed question و سؤال‌های اتمیکِ validatorدار | operational | تبدیل پرسش‌های پرارزش به protocol/evidence/decision |
| Companies, products and books | inventory شمارش مستقل از noteها دارد | developing | پوشش وسیع‌تر شرکت‌های نمونه، product architecture و کتاب‌های حوزه‌های باقی‌مانده |
| Research/commercial pipelines | templateها، backlog، evidence log و status-gateها حاضرند | operational | evidence واقعی، pilot و decisionهای قابل‌ردیابی |
| Graph integrity | validator/graph report: zero unresolved and orphan (355 notes, 2444 edges) | structurally complete | rerun after changes |
| Source ledger | 161 source IDs validated against notes | operational | quality/full-text review و claim-level audit |
| Risk/portfolio theory | atomic notes و MOCها | developing | primary evidence برای high-importance debt |
| Scenario library | 10 scenario templates | structurally complete | calibrated shocks, holdings data, decision use |
| Experiments | reproducible proxy-data artifacts؛ strict commercial gate عمداً proxyها را برای verification/license/investability/corporate-actions/calendar رد می‌کند | exploratory | investable licensed data and calibrated costs |
| Iran research | nodes, official-domain candidates, Akhza, GAM, Gold funds و یک anchor قانونی | seed/unverified | متن رسمی/به‌روز، coverage/license، داده و interviews |
| Commercial ideas | template, scoring and discovery protocol | hypothesis stage | customer evidence, pilot and WTP |
| Open-source intelligence | 8 tools ([[PyPortfolioOpt]], [[Riskfolio-Lib]], [[CVXPY]], [[Qlib]], [[OpenBB]], [[arch]], [[statsmodels]], [[pyfolio]]) با شناسنامه و لایسنس | operational | version pinning and dependency review |
| Audit orchestration | `audit_suite.py` research mode passes (0 failures) | operational | commercial mode stays blocked until a commercial-ready dataset exists |
| Evidence remediation | پنج گلوگاه محتوایی high-priority در [[Research Backlog]] owner/exit artifact/state دارند | operational | اجرای artifactها و کاهش بدهی، نه صرفاً تغییر state |

## Non-completion conditions

این vault نباید `complete` تلقی شود تا زمانی که high-importance evidence debt، experiment proxy limitation، research ایران و commercial validation باقی‌اند. شاخص‌های ساختاری سالم فقط شرط لازم‌اند، نه اثبات کیفیت پژوهش.

## Next proof-bearing actions

1. اجرای [[Commercial Discovery Protocol]] با evidence log واقعی و رضایت‌مند.
2. ثبت dataset investable با license و corporate-action lineage برای [[Experiment 001 - Allocation Robustness]].
3. full-text extraction برای paper notes و افزودن data/method/limitation.
4. اجرای [[Research Backlog#Evidence-remediation queue]] و کاهش high-importance بدون source ID بر پایهٔ منابع اولیه، بدون overclaim.
