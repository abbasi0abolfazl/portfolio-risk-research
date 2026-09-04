# Portfolio & Risk Management Research OS

یک **گراف دانش پژوهش‌محور و شواهد‌محور** برای مدیریت پرتفوی، مدیریت ریسک، سرمایه‌گذاری کمی و کشف فرصت‌های تجاری. این vault برای یادگیری، پژوهش، آزمایش کمی، طراحی سیستم ریسک، پژوهش سرمایه‌گذاری و اتصال آینده به RAG/AI-agent طراحی شده است.

## اصول

- هر ادعای مهم باید به منبع یا وضعیت `verification_status: unverified` متصل باشد.
- دانش تثبیت‌شده، شواهد پژوهشی، نظر متخصص، مشاهده، فرضیه و ایده تجاری از هم جدا می‌شوند.
- یادداشت‌ها اتمیک‌اند؛ پوشه‌ها فقط ناوبری اولیه هستند و روابط معنایی در متن و frontmatter ثبت می‌شوند.
- کیفیت منبع با `source_quality` از A تا D ثبت می‌شود؛ منابع D برای ایده و مشاهده‌اند، نه اثبات واقعیت.
- یادداشت جدید معمولاً با `maturity: seed` آغاز می‌شود و با پژوهش ارتقا می‌یابد.
- فقط MOC، template، log و question-scaffoldهای فاقد ادعای بیرونی می‌توانند `evidence_required: false` داشته باشند؛ این برچسب هرگز راهی برای معاف‌کردن concept، company، product یا claim از provenance نیست.

## مسیرهای نمونه

- [[Portfolio Management MOC]] → [[Asset Allocation]] → [[Portfolio Optimization]] → [[Mean-Variance Optimization]] → [[Covariance Matrix]] → [[Estimation Risk]] → [[Shrinkage Estimation]]
- [[Risk Management MOC]] → [[Tail Risk]] → [[Expected Shortfall]] → [[Stress Testing]] → [[Portfolio Insurance]]
- [[Commercial Opportunities MOC]] → [[Portfolio Analytics API]] → [[Portfolio Risk Engine]] → [[Datasets MOC]]

## چرخه پژوهش

`Source → Observation → Concept → Question → Hypothesis → Evidence → Experiment → Insight → Decision / Commercial Idea`

## ساختار

پوشه‌های شماره‌گذاری‌شده دامنه‌ها و انواع دارایی را جدا می‌کنند؛ `00_System` قواعد و اسکریپت‌ها، `01_MOCs` نقشه‌های محتوا، `90_Templates` قالب‌ها و `91_Source_Ledger` دفتر منابع را نگه می‌دارند. عمق زیاد پوشه‌ای ممنوع است؛ اتصال‌ها باید با wiki-link و رابطه‌های معنایی ساخته شوند.

## گردش کار عامل پژوهش

راهنمای کامل در [[00_System/Research-Agent]]. پیش از ایجاد یادداشت، عنوان/alias را جست‌وجو کن، منبع را ارزیابی کن، ادعاها را به منبع وصل کن، روابط و پرسش‌ها را ثبت کن، و state/backlog را به‌روز کن.

## کنترل کیفیت

از مسیر ریشه اجرا کنید:

```bash
python3 00_System/scripts/validate_vault.py .
```

این ابزار frontmatter ضروری، لینک‌های unresolved، یادداشت‌های orphan و منابع بدون ledger را گزارش می‌کند. خروجی ابزار جایگزین قضاوت پژوهشی نیست.

برای اجرای smoke test آزمایش allocation:

```bash
python3 22_Experiments/run_allocation_experiment.py \
  22_Experiments/smoke_prices.csv \
  --config 22_Experiments/smoke_config.json \
  --output /tmp/allocation-smoke.json
```

این داده synthetic است و نباید به‌عنوان performance evidence تفسیر شود.

برای اجرای تکرارپذیرِ پژوهشی با proxyهای رسمی French (نه دادهٔ investable)، ابتدا فایل ZIP رسمی `10 Industry Portfolios [Daily]` را دریافت کنید و سپس:

```bash
python3 22_Experiments/import_french_industries.py /path/to/10_Industry_Portfolios_Daily_CSV.zip \
  --prices 22_Experiments/data/french_10_industries_2016_2025_indexes.csv \
  --metadata 22_Experiments/data/french_10_industries_2016_2025_metadata.json \
  --source-url https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/ftp/10_Industry_Portfolios_Daily_CSV.zip
python3 22_Experiments/run_allocation_experiment.py \
  22_Experiments/data/french_10_industries_2016_2025_indexes.csv \
  --config 22_Experiments/french_industries_config.json \
  --output 22_Experiments/results/experiment_001_french_2016_2025.json
```

هم URL و هم checksum باید با metadata بازبینی شوند؛ خروجی این مسیر exploratory است و evidence عملکرد یا توصیهٔ سرمایه‌گذاری نیست.

هر artifact runner شامل SHA-256 داده، config و نسخهٔ فایل runner است؛ پیش از مقایسهٔ نتیجه‌ها، این سه hash را کنترل کنید.

پیش از تفسیر هر اجرای داده‌ای، manifestهای dataset را نیز بررسی کنید:

```bash
python3 00_System/scripts/validate_dataset_manifests.py .
```

این gate، source ID/URL، checksum، بازه، ستون‌ها، وضعیت مجوز، investability و hash فایل مشتق‌شده را کنترل می‌کند. هشدار `not_verified_for_commercial_use` مانع اجرای پژوهشی نیست، اما استفادهٔ product/commercial را مسدود می‌کند.

برای gate سختِ product/commercial اجرا کنید:

```bash
python3 00_System/scripts/validate_dataset_manifests.py . --require-commercial
```

این حالت فقط datasetی را می‌پذیرد که `verification_status: verified`، `license_status: verified_for_commercial_use`، `investability: true` و status تأییدشده برای corporate actions و calendar داشته باشد. proxyهای French فعلی باید عمداً این gate را fail کنند.

گزارش graph health در [[00_System/Graph Health]] قرار دارد و با این دستور به‌روزرسانی/بررسی می‌شود:

```bash
python3 00_System/scripts/graph_report.py . --format markdown
```

برای گزارش بدهی شواهد و provenance:

```bash
python3 00_System/scripts/evidence_report.py . --format markdown
```

گزارش علاوه بر بدهی noteها، تعداد source IDهای ledger و source IDهای استفاده‌شده را نیز نشان می‌دهد. `unknown_source_ids` باید خالی باشد؛ sourceهای ثبت‌شده اما استفاده‌نشده نیز برای پاک‌سازی یا اتصال آگاهانه گزارش می‌شوند. `evidence_required: false` فقط برای artefactهای ناوبری/فرآیندِ بدون ادعا مجاز است و جداگانه از بدهی محتوایی گزارش می‌شود.

برای نگاشت audit-ready از هر source به noteهای استفاده‌کننده:

```bash
python3 00_System/scripts/source_usage_report.py .
```

برای audit پوشش core taxonomy:

```bash
python3 00_System/scripts/taxonomy_coverage.py .
```

این ابزار فقط وجود یک note یا alias متناظر را می‌سنجد؛ کیفیت شواهد یا کفایت پژوهش را اثبات نمی‌کند.

برای کنترل قرارداد frontmatter ایده‌های تجاری:

```bash
python3 00_System/scripts/validate_commercial_ideas.py .
```

برای کنترل evidence log تجاری (که در شروع باید صفر entry داشته باشد):

```bash
python3 00_System/scripts/validate_commercial_evidence.py .
```

این validator ساختار entryهای مصاحبه/pilot را می‌سنجد؛ نه صحت گفت‌وگو، رضایت، یا product-market fit را.

`validate_commercial_ideas.py` نیز status را به log وصل می‌کند: `hypothesis` حداقل یک entry و `validated` پنج signal تأییدشده و یک pilot تأییدشده می‌خواهد.

برای کنترل ساختار سؤال‌های پژوهشی:

```bash
python3 00_System/scripts/validate_research_questions.py .
```

هر سؤال اتمیک باید hypothesis، data/method، output/decision و falsifier/limitations داشته باشد.

برای کنترل اینکه بدهی‌های محتواییِ high-priority در [[00_System/Research Backlog]] صاحب، artifact خروج و وضعیت دارند:

```bash
python3 00_System/scripts/validate_research_backlog.py .
```

این gate کیفیت یا صحت evidence را تأیید نمی‌کند و اجازه نمی‌دهد MOC یا template به‌اشتباه جای شواهد بیرونی جا زده شود.

برای inventory ساختار specification (پوشه‌ها، MOCهای هسته و حداقل seed questionها):

```bash
python3 00_System/scripts/scope_inventory.py .
```

شمارش company/product/book در این خروجی، معیار کیفیت یا کفایت commercial intelligence نیست.

برای اجرای همهٔ gateهای پژوهشی در یک فرمان:

```bash
python3 00_System/scripts/audit_suite.py .
```

برای افزوده‌شدن gate سخت dataset تجاری:

```bash
python3 00_System/scripts/audit_suite.py . --commercial
```

حالت تجاری تا ثبت dataset مناسب باید fail شود؛ این یک stop condition است، نه موفقیت پژوهشی.


## خلاصه طرح (Option Brief)

برای مشاهده خلاصه ساختاریافته ایده، مسئله، فرصت و مدل کسب‌وکار این پروژه، به فایل [Option Brief Format.md](Option%20Brief%20Format.md) مراجعه کنید.
