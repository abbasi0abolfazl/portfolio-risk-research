# Research State

## Current Coverage

هسته اولیه در معماری vault، نظریه پرتفوی، ریسک، تخصیص دارایی، روش‌های کمی، عملکرد، عوامل، رفتار و فرصت‌های نرم‌افزاری ایجاد شده است. عمق ادبیات و داده‌های ایران هنوز محدود و نیازمند پژوهش دوره‌ای است.

## Strongest Knowledge Areas

- رابطه تخصیص دارایی، بهینه‌سازی و خطای برآورد
- زنجیره ریسک بازار، نقدشوندگی، tail risk و stress testing
- جداسازی ادعا، شواهد و فرضیه
- landscape محصولی Aladdin، Barra PortfolioManager، Bloomberg PORT، FactSet Portfolio Analytics و Morningstar Direct

## Weakest Knowledge Areas

- بازارهای ایران و کیفیت/هزینه داده
- credit risk و counterparty risk
- ادبیات تجربی مدرن و مقایسه پس از هزینه معاملات
- evidence مستقل برای عملکرد/برتری محصولات؛ product pages صرفاً capability claims هستند.
- credit/liquidity/derivatives هنوز از نظر paper-level evidence و داده محلی کم‌عمق‌اند.

## Recent Additions

- معماری کامل پوشه‌ها و قالب‌های اتمیک
- MOCهای ریشه
- یادداشت‌های بنیادی و نقشه pipeline پژوهش/تجاری
- یادداشت‌های company/product و source-ledger برای landscape رسمی
- شناسنامه datasetها، ابزارهای Python و طراحی Experiment 001
- graph-health snapshot: 355 notes، 2444 edges، 0 orphan note، 0 unresolved link و 0 validator errors
- evidence snapshot: 151 note `unverified` و 0 note `verified` بدون source ID؛ 161 منبع ledger اکنون به noteها ارجاع دارند (0 منبع استفاده‌نشده یا ناشناخته).
- توسعه ساختاری کامل در شاخه‌های `28_Open_Source` ([[CVXPY]]، [[Qlib]]، [[OpenBB]])، `26_Reports` ([[BCBS 239 - Risk Data Aggregation and Reporting]]، [[IMF Global Financial Stability Report]]، [[BIS - Principles for the Management of Credit Risk]])، `29_People` ([[Harry Markowitz]]، [[William Sharpe]]، [[Eugene Fama]]، [[Nassim Nicholas Taleb]]، [[Marcos Lopez de Prado]])، `30_Case_Studies` ([[LTCM Collapse 1998]]، [[2008 Global Financial Crisis]]، [[2010 Flash Crash]]، [[Archegos Capital Collapse 2021]]، [[UK LDI Crisis 2022]]) و `33_Emerging_Trends` ([[Generative AI in Quantitative Research]]، [[DeFi and Automated Market Makers Risk]]، [[Alternative Data in Asset Management]]، [[Quantum Computing in Portfolio Optimization]]).
- تعمیق تخصصی شاخه‌های کتاب‌ها ([[Options Futures and Other Derivatives - Hull]]، [[Active Portfolio Management - Grinold Kahn]]، [[Risk and Asset Allocation - Meucci]])، مقالات بنیادین ([[Black Scholes 1973 - Pricing of Options]]، [[Meucci 2008 - Fully Flexible Views Entropy Pooling]]، [[Lopez de Prado 2016 - Building Diversified Portfolios HRP]])، ابزارهای محاسباتی پایتون ([[arch]]، [[statsmodels]]، [[pyfolio]]) و ابزارهای ساختار بازار ایران ([[Iran Islamic Treasury Bills]]، [[Iran GAM Certificates]]، [[Iran Gold Funds]]).
- ایجاد [[Datasets MOC]] و اتصال کامل به تمام پایگاه‌های داده و نقشه روش‌های کمی.
- پیاده‌سازی و استقرار کامل عامل پژوهش هوشمند (Research Agent) شامل قواعد پروژه در [[AGENTS.md]]، مهارت اختصاصی `.agents/skills/portfolio-research/SKILL.md`، ثبت ساب‌ایجنت `portfolio-research-agent` و ابزار خط فرمان خودکارساز [[00_System/scripts/research_agent.py]].
- `Liquidity Spirals` با مقالهٔ اولیهٔ Brunnermeier–Pedersen به زنجیرهٔ market liquidity، funding liquidity، margin، leverage و stress testing متصل شد؛ این یک سازوکار نظریِ مشروط است، نه پیش‌بینی بحران برای بازار مشخص.
- `Fire Sales` با روش Duarte–Eisenbach به liquidity spiral، deleveraging، price impact، systemic risk و سناریوی بحران نقدشوندگی متصل شد؛ معیار آن به balance sheet و دادهٔ آمریکا محدود است.
- `Concentration Risk` به diversification، factor model، liquidity و fire sale متصل شد؛ evidenceِ تمرکز صنعتی در صندوق‌های فعال آمریکا به‌جای توصیهٔ عمومی، به‌عنوان tension پژوهشی ثبت شده است.
- `Treynor Ratio`، `Jensen Alpha` و `Modigliani–Modigliani Measure` با منابع روش‌شناختی به graph عملکرد افزوده شدند؛ هیچ‌کدام برتری manager یا strategy را اثبات نمی‌کنند و به benchmark/model/cost assumptions وابسته‌اند.
- `Sovereign Wealth Funds` با Santiago Principles به هدف سرمایه‌گذاری، allocation، limit، risk framework، monitoring و performance reporting وصل شد؛ اصول داوطلبانه‌اند و جایگزین قانون/ارزیابی صندوق خاص نیستند.
- `Distributionally Robust Optimization` از aliasِ Robust Optimization به note مستقل با ambiguity set، moment uncertainty، sensitivity و boundary عملکردی تبدیل شد؛ انتخاب set همچنان یک منبع model risk است.
- `Online Portfolio Selection` با Universal Portfolios به portfolio optimization، rebalancing، Kelly، cost و backtesting متصل شد؛ guarantee آن asymptotic و نسبت به benchmark hindsight است، نه performance live.
- دامنهٔ ممیزی به ۱۳۹ گره توسعه یافت و alternatives، مدیریت/ارزش‌گذاری مدیر، مفاهیم رفتاری، سنجه‌های performance و covariance پویا را نیز پوشش می‌دهد؛ پوشش ساختاری کامل است، اما این گره‌های تازه هنوز evidence-backed نیستند.
- یک `Iran Regulatory Perimeter` با متن بازنشرشدهٔ قانون مصوب ۱۳۸۴ و log صریح timeout دامنه‌های رسمی افزوده شد؛ این یک مرز پژوهشی است و جایگزین متن رسمی/مشاورهٔ حقوقی نیست.
- `Omega Ratio`، `Dynamic Covariance` و `Mental Accounting` با منابع مشخص تکمیل شدند؛ تأیید آن‌ها به تعریف/روش محدود است، نه توصیه یا اعتبارسنجی عملکردی.
- `Return Distribution`، `Valuation` و `Performance Contribution` نیز با منابع متناسب تکمیل شدند؛ این وضعیت هیچ برتری سرمایه‌گذاری یا قیمت‌گذاری قابل‌اجرا را اثبات نمی‌کند.
- `Foreign Exchange`، `Commodities` و `Gold` اکنون provenance محدود دارند؛ Gold همچنان به دلیل استفاده از منبع صنعت و سه گره به‌دلیل ناهم‌دامنه‌بودن شواهد، `unverified` باقی مانده‌اند.
- مبانی option، futures، forwards، swaps، CDS و delta/vega hedging با Hull و ISDA ثبت شدند؛ هیچ‌کدام به دلیل ریسک مدل، بازار و حقوقی به `verified` ارتقا نیافتند.
- Risk Parity، HRP و LDI با منابع تخصصی متصل شدند؛ نتیجهٔ comparative یا out-of-sample آن‌ها همچنان نیازمند protocol و دادهٔ مشخص است.
- Heston stochastic volatility، APT، EMH، currency exposure و scenario-library metadata نیز به منابع متناسب متصل شدند؛ scenario templates کماکان پیش‌بینی یا calibration نیستند.
- همهٔ noteهای `verified` اکنون حداقل یک source ID دارند. `Calmar Ratio` و دو MOC پژوهشی به‌دلیل نداشتن شاهد/ادعای بیرونی متناسب به `unverified` بازتنظیم شدند.
- Goal-based allocation، factor risk model، copula و equities provenance محدود دارند؛ هیچ‌کدام را نمی‌توان evidence عملکرد یا implementation یک بازار محلی تلقی کرد.
- Tax-aware portfolio management، monitoring و risk-engine design به منابع روش/حاکمیت متصل‌اند؛ BCBS 239 برای بانک‌هاست و به‌خودی‌خود الزام یا مجوز محصول غیر بانکی ایجاد نمی‌کند.
- `Commercial Evidence Log` و validator آن افزوده شدند؛ log عمداً صفر entry دارد و هیچ customer evidence یا validation تجاریِ ساختگی ثبت نشده است.
- dataset validator اکنون حالت `--require-commercial` دارد؛ دو proxy French در این gate عمداً برای verification، license، investability، corporate-actions و calendar رد می‌شوند تا استفادهٔ product/commercial پیش از lineage کامل مسدود بماند.
- شش سؤال اتمیک اکنون hypothesis، data/method، output/decision و falsifier/limitations اجباری دارند و با validator جداگانه کنترل می‌شوند.
- `audit_suite.py` همهٔ gateهای پژوهشی را یکجا اجرا می‌کند؛ حالت `--commercial` عمداً تا اضافه‌شدن dataset واجد مجوز و lineage کامل fail می‌شود.
- صف remediation در [[Research Backlog]] پنج گلوگاه شواهدِ محتوایی را به owner role، artifact خروج و state متصل می‌کند؛ blockedهای ایران و dataset تجاری همچنان proof واقعی می‌خواهند و task complete نیستند.
- implementation bridge notes برای market impact، rebalancing، constraints، hedging و attribution
- smoke test Experiment 001 در 2026-08-23 با fixture مصنوعی، سه baseline و 20 مشاهدهٔ out-of-sample برای هر روش با موفقیت اجرا شد؛ نتیجه evidence عملکردی نیست.
- اجرای اولیه و sensitivity grid Experiment 001 با proxyهای رسمی French برای 10 و 30 industry portfolio در بازهٔ 2016–2025 انجام شد؛ metadata/checksum و artifact تکرارپذیر ثبت شده‌اند. بازبینی grid یک overcount در turnover cost را آشکار کرد؛ runner اصلاح و تمام artifactها بازتولید شدند. نتیجه صرفاً exploratory است و ranking نسبت به سناریو و universe ثابت نیست.

## Important Questions

به [[Research Questions MOC]] و پوشه [[21_Research_Questions]] مراجعه شود.

## High-Priority Research

1. مقایسه robust optimization، HRP و mean-variance پس از هزینه معاملات.
2. طراحی سناریوهای تورم/ارز/نقدشوندگی برای پرتفوی‌های ایران.
3. اعتبارسنجی نیاز بازار به Portfolio Analytics API.
4. sensitivity و robustness Experiment 001 نسبت به window، هزینه، universe و proxyهای داده؛ بدون ادعای investability پیش از داده/مجوز مناسب.

## Commercial Opportunities

[[Portfolio Analytics API]]، [[Automated Risk Monitoring]] و [[AI Investment Copilot]] در مرحله observation/hypothesis هستند، نه فرصت اثبات‌شده.

## Experiments Worth Running

- backtest با walk-forward و هزینه معاملات
- stress matrix برای شوک‌های macro
- ارزیابی کیفیت explanation در copilot با مجموعه‌سؤالات کنترل‌شده
- مقایسه walk-forward روش‌های MVO، HRP و risk parity با turnover/cost sensitivity
- stress matrix برای default، recovery، margin و liquidity shock

## Knowledge Gaps

در [[Knowledge Gaps]] ثبت شده‌اند.

## Scope audit

وضعیت requirementها و شرط‌های ناتمام‌بودن در [[Scope Audit]] نگه‌داری می‌شود.

## Next Research Directions

تکمیل ledger با منابع اولیه، افزودن paper notes، سپس ساخت dataset/experiment برای مسیرهای منتخب.
