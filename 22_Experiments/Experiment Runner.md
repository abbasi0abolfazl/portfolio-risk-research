---
type: tool
domain: experiments
maturity: seed
importance: high
confidence: medium
created: 2026-08-23
updated: 2026-08-23
aliases: [Experiment Runner]
tags: [tool, experiments]
sources: [SRC-032, SRC-035]
related: [[Experiment 001 - Allocation Robustness]], [[Research-Agent]]
verification_status: verified
---

# Experiment Runner

اسکریپت `22_Experiments/run_allocation_experiment.py` یک baseline شفاف برای خواندن price CSV، ساخت returns و اجرای MVO، HRP و approximate risk parity فراهم می‌کند. turnover cost در اولین return هر holding period—یعنی زمان اجرای rebalance—کسر می‌شود، نه در تمام روزهای holding period. config اختیاری `impact_cost_bps` یک جزء مربعی `impact_cost_bps × turnover²` به هزینهٔ flat اضافه می‌کند؛ این sensitivity proxy است، نه calibration اجرای واقعی. هر artifact، SHA-256 دادهٔ ورودی، config و فایل runner و نیز نام assetها را ثبت می‌کند. تا وقتی داده واقعی، license، checksum و config پژوهشی ثبت نشده‌اند، خروجی smoke test نتیجه پژوهشی محسوب نمی‌شود.
