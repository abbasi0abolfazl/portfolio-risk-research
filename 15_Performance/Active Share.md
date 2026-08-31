---
type: metric
domain: performance
maturity: developing
importance: medium
confidence: medium
created: 2026-08-23
updated: 2026-08-23
aliases: [Active Share]
tags: [performance, active-management]
sources: [SRC-114]
related: [[Tracking Error]], [[Information Ratio]], [[Portfolio Constraints]], [[Portfolio Performance]]
verification_status: verified
---

# Active Share

## Definition

Active Share سهمی از holdings پرتفوی است که با holdings benchmark تفاوت دارد. در convention مقالهٔ Cremers–Petajisto، برای weights هم‌تاریخ و universe هم‌تراز، به‌صورت زیر محاسبه می‌شود:

`Active Share = 0.5 × Σ |w_portfolio,i − w_benchmark,i|`.

در صندوق‌های long-only مورد مطالعه، مقدار معمولاً بین 0 تا 100٪ تفسیر می‌شود. treatment cash، مشتقه‌ها، shortها، look-through fund holdings و دارایی‌های خارج از benchmark باید پیشاپیش مشخص شود؛ در غیر این صورت عدد قابل‌مقایسه نیست.

## Relation to tracking error

Active Share فاصلهٔ holdings از benchmark را وزن‌دهی می‌کند، در حالی که [[Tracking Error]] volatilityِ active return را می‌سنجد و به covariance بازده‌ها حساس است. بنابراین portfolio متنوع با stock-selection می‌تواند Active Share بالا و tracking error پایین داشته باشد؛ در مقابل، factor/sector bet می‌تواند tracking error بالا با فاصلهٔ holdings محدود ایجاد کند. این دو metric مکمل‌اند، نه جانشین.

## Evidence scope

`SRC-114` Active Share را برای domestic U.S. equity mutual funds در 1980–2003 محاسبه و رابطهٔ آن را با ویژگی‌های fund و benchmark-adjusted performance مطالعه می‌کند. نتایج reportedِ عملکرد و persistence به sample، benchmark-selection، disclosure frequency و specification آن پژوهش محدودند و skill یا outperformance صندوق/بازار دیگر را پیش‌بینی نمی‌کنند.

## Implementation controls

- تاریخ holdings صندوق و benchmark باید هماهنگ باشد؛ مقاله mismatchهای باقی‌مانده را حذف می‌کند.
- benchmark باید با mandate و prospectus/سیاست سرمایه‌گذاری سازگار باشد؛ انتخاب benchmark پس از مشاهدهٔ نتیجه، bias ایجاد می‌کند.
- corporate actions، cash، derivatives، price stale و coverage ناقص باید در data lineage ثبت شوند.
- Active Share به‌تنهایی turnover، liquidity، tax، capacity یا cost اجرای active bet را اندازه نمی‌گیرد.

## Commercial relevance

برای [[Portfolio Analytics API]]، metric فقط در کنار benchmark provenance، as-of date، coverage و توضیح active bets قابل‌ممیزی ارزش دارد. dashboard صرفِ percent بدون این metadata می‌تواند گمراه‌کننده باشد.

## Sources

`SRC-114` در [[Source Ledger]]؛ برای تعریف و evidence sample-specific. به [[Benchmarking]] و [[Portfolio Performance]] نیز مراجعه کنید.
