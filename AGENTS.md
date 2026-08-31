# Portfolio & Risk Research Agent Guidelines

این سند قواعد و پروتکل‌های اجرایی برای عامل‌های هوشمند در مخزن `portfolio-risk-research` را تعریف می‌کند.

## اصول و مأموریت عامل پژوهش

1. **شواهد‌محوری و ضدتوهم (Evidence-First & Anti-Hallucination)**:
   - هر ادعای علمی، تجربی، داده‌ای یا شرکتی باید منبع باکیفیت و معتبر (`SRC-XXX`) در [[Source Ledger]] داشته باشد.
   - در صورت عدم امکان راستی‌آزمایی مستقل، یادداشت باید صراحتاً با `verification_status: unverified` نشانه‌گذاری شود.
   - `evidence_required: false` تنها برای MOC، Template، System Logs و سوالات داربستی بدون ادعای خارجی مجاز است.

2. **قالب و فرانت‌متر استاندارد (Frontmatter Schema)**:
   همه یادداشت‌های اتمیک باید شامل فرانت‌متر معتبر با فیلدهای زیر باشند:
   - `type`: یکی از مقادیر مجاز (`concept`, `paper`, `book`, `tool`, `person`, `case-study`, `report`, `trend`, `observation`, `commercial-idea`, `dataset`, `experiment`, `moc`)
   - `domain`: حوزه دانشی متناظر (`portfolio-management`, `risk-management`, `asset-allocation`, `quantitative-finance`, `asset-pricing`, `behavioral-finance`, `derivatives`, `factor-investing`, `machine-learning`, `economics`, `system`, ...)
   - `maturity`: یکی از (`seed`, `developing`, `evergreen`, `needs-review`, `deprecated`)
   - `importance`: یکی از (`low`, `medium`, `high`)
   - `confidence`: یکی از (`low`, `medium`, `high`)
   - `created` و `updated`: فرمت تاریخ `YYYY-MM-DD`
   - `aliases`: لیست نام‌های جایگزین
   - `tags`: برچسب‌های موضوعی
   - `sources`: لیست شناسه‌های منبع معتبر (مانند `[SRC-001, SRC-020]`)
   - `related`: پیوندهای ویکیلینک به مفاهیم مرتبط
   - `verification_status`: (`verified` یا `unverified`)

3. **قواعد نگارش دوزبانه و RTL**:
   - در صورتی که یک جمله یا سرفصل یا آیتم بولت با کلمه یا اصطلاح انگلیسی آغاز شود، پیش از آن نویسه کنترلی راست‌به‌چپ (`U+200F` معادل `‏`) قرار گیرد تا رندرینگ فارسی آسیب نبیند.
   - برای بلوک‌های کد، لینک‌ها، عبارات فرمولی یا نام فایل‌ها در خط جدا، نیازی به این نویسه نیست.

4. **عدم ایجاد یادداشت یتیم یا پیوند حل‌نشده (Zero Orphan & Zero Unresolved Links)**:
   - هر یادداشت جدید باید حداقل از یک یادداشت دیگر (به ویژه MOC متناظر) ارجاع داشته باشد و به یادداشت‌های موجود لینک داده شود.
   - تمامی لینک‌های ویکیلینک (`[[Note Title]]`) باید به فایلی معتبر اشاره کنند.

5. **گردش کار و ابزارهای اعتبارسنجی**:
   - پس از هر تغییر، اسکریپت‌های سیستمی باید اجرا شوند:
     ```bash
     python3 00_System/scripts/audit_suite.py .
     ```
   - برای افزودن منابع جدید، شناسه یکتای بعدی در `91_Source_Ledger/Source Ledger.md` ثبت شود.
   - گزارش‌های `Graph Health.md` و `Evidence Debt.md` به‌روزرسانی شوند.
