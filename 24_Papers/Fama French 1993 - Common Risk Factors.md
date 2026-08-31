---
type: paper
domain: asset-pricing
maturity: developing
importance: high
confidence: high
created: 2026-08-23
updated: 2026-08-23
aliases: [Common Risk Factors in the Returns on Stocks and Bonds]
tags: [paper, factors, asset-pricing]
sources: [SRC-020, SRC-110]
related: [[Factor Investing MOC]], [[CAPM]], [[Factor Risk Model]], [[Value Factor]], [[Size Factor]], [[Experiment 001 - Allocation Robustness]]
verification_status: verified
---

# Common Risk Factors in the Returns on Stocks and Bonds

## Citation

Fama, Eugene F. and Kenneth R. French (1993), *Journal of Financial Economics*, 33(1), 3–56. [[Source Ledger]] SRC-020.

## Research question

آیا چند factor مشترک variation و average returns در سهام و bonds را توضیح می‌دهند؟

## Method and data

متنِ بررسی‌شده از regressionهای time-series ماهانهٔ excess return استفاده می‌کند. متغیرهای توضیحی عبارت‌اند از `RM-RF`، portfolioهای mimicking برای size (`SMB`) و book-to-market (`HML`)، و دو عامل term-structure با نام‌های `TERM` و `DEF`؛ interceptها معیار آزمون توضیح average returns هستند. بازده‌های هدف شامل 25 پرتفوی سهامِ مرتب‌شده بر اساس size و BE/ME، دو سبد government bond با سررسید متفاوت و پنج گروه رتبه‌بندی corporate bond است.

ساخت portfolio سهام بر پایهٔ CRSP/COMPUSTAT است: در ژوئن هر سال، size و BE/ME دسته‌بندی می‌شوند و paper بازهٔ July 1963 تا December 1991 (342 ماه) را برای regressionهای 25 portfolio گزارش می‌کند. این sample تاریخیِ آمریکا است؛ به داده‌های French library امروز، بازارهای دیگر یا اجرای investable پس از هزینه قابل‌تعمیم نیست.

## Main findings as reported in the inspected text

مقاله پنج factor را بررسی می‌کند: market، size و book-to-market برای سهام، و maturity/default-related برای bonds. برای portfolioهای آزموده‌شده، متن گزارش می‌کند که `RM-RF`، `SMB` و `HML` بخش مهمی از variation مشترک سهام و cross-section average returns را توضیح می‌دهند؛ `TERM` و `DEF` در variation بازده bondها نقش پررنگ دارند و پیوند stock/bond عمدتاً از کانال term structure مطرح می‌شود. low-grade corporate bond یک استثنای مهم در تفسیر نقش عامل‌های سهام است.

## Interpretation boundary

این یافته‌ها claim مقاله در sample و specification آن‌اند؛ به‌معنی causal proof، universal factor premium یا investable net-of-cost strategy نیست.

## Access and extraction status

یک PDF متن‌کاملِ غیرcanonical با عنوان/صفحات متناظر با مقاله دیده شد و method/data بالا از آن استخراج شده است. `SRC-110` میزبانِ ناشر یا author archive نیست و distribution licence/authority آن تأیید نشده؛ بنابراین برای citation صفحه/معادله، بازتوزیع، یا رفع کامل بدهیِ full-text کافی نیست. [[Full-text Access Register]] این مرز را نگه می‌دارد.

## Limitations

- بازه، universe و data vendorهای مقاله، نتیجه را به بازار آمریکا و زمان مطالعه محدود می‌کنند.
- factor-mimicking portfolioها به breakpoint، accounting data، timing و definition وابسته‌اند.
- intercept نزدیک صفر در regressionهای مقاله نه تضمین model truth است و نه test مستقلی برای capacity، turnover، tax، shorting یا هزینهٔ معامله.
- مقاله از factorهای مورد آزمون و model specification خود نتیجه می‌گیرد؛ factor selection و data-snooping در application مدرن باید protocol مستقل داشته باشد.

## Connections

به [[CAPM]]، [[Factor Risk Model]] و [[Fama French Data Library]] متصل است. replication باید universe، sorting، frequency، risk-free rate، data vintage و transaction costs را ثبت کند.

## Questions raised

آیا factorها در بازارهای نوظهور و پس از هزینه‌ها پایدارند؟ → [[Initial Research Questions]]
