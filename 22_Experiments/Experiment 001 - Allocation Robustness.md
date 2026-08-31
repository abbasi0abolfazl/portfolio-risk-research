---
type: experiment
domain: asset-allocation
status: preliminary
maturity: developing
importance: high
confidence: low
created: 2026-08-23
updated: 2026-08-23
aliases: [Allocation Robustness Experiment]
tags: [experiment, MVO, HRP, risk-parity]
sources: [SRC-011, SRC-012, SRC-014, SRC-015, SRC-035]
related: [[Question 01 - Covariance Stability]], [[Question 02 - HRP Robustness]], [[Mean-Variance Optimization]], [[HRP]], [[Risk Parity]], [[Transaction Costs]], [[Experiment Runner]], [[Fama French Data Library]], [[FRED and ALFRED]], [[PyPortfolioOpt]], [[Riskfolio-Lib]]
verification_status: unverified
---

# Experiment 001 - Allocation Robustness

## Research question

آیا MVO، HRP و Risk Parity در برابر انتخاب estimator، window، regime و transaction cost رفتار robustتری دارند؟

## Design

- Universe: ابتدا یک universe چنددارایی با داده‌ای که license آن روشن است؛ universe نهایی هنوز انتخاب نشده.
- Data: prices/returns از dataset ثبت‌شده، macro regime از [[FRED and ALFRED]] در صورت نیاز.
- Estimators: sample covariance و shrinkage؛ expected return baseline ساده و شفاف.
- Methods: MVO با constraints، HRP و risk parity.
- Protocol: rolling walk-forward؛ fit فقط روی گذشته، rebalance در زمان مشخص، cost و turnover در P&L.
- Scenarios: baseline، high-volatility، correlation shock و cost sensitivity.

## Metrics

annualized return/volatility، Sharpe، Expected Shortfall، maximum drawdown، turnover، realized-vs-forecast risk، concentration و worst rolling period.

## Falsification / stop conditions

اگر نتیجه فقط با یک window، solver یا cost assumption ظاهر شود، claim عمومی متوقف و به sensitivity محدود می‌شود. هیچ برتری پیشینی فرض نمی‌شود.

## Reproducibility

نسخه Python/dependencies، data URL، access date، checksum، config، random seed، execution timestamp و output hash باید در log ثبت شوند.

## Implementation status

`run_allocation_experiment.py` اکنون baselineهای dependency-free برای MVO، HRP و approximate risk parity، walk-forward، turnover cost و summary metrics را اجرا می‌کند. فایل‌های `smoke_prices.csv` و `smoke_config.json` فقط برای smoke test هستند و evidence سرمایه‌گذاری محسوب نمی‌شوند.

## Smoke-test record

در 2026-08-23، runner با fixture مصنوعی و config شامل `window=10`، `rebalance_period=5`، `transaction_cost_bps=10` و سه روش `mvo`، `hrp` و `risk_parity` با status `completed` اجرا شد؛ برای هر روش 20 مشاهدهٔ out-of-sample تولید شد. این رکورد فقط سلامت مسیر اجرایی، schema خروجی و محاسبهٔ metricها را نشان می‌دهد؛ ارقام بازده/Sharpe آن به‌دلیل مصنوعی بودن داده هیچ evidence عملکردی نیستند.

## Preliminary research run — French industry proxies

در 2026-08-23، دادهٔ روزانهٔ `10 Industry Portfolios` از [[Fama French Data Library]] برای بازهٔ 2016-01-01 تا 2025-12-31 دریافت شد. importer بازده‌های value-weighted را از سطح 100 به indexهای تجمعی تبدیل کرد؛ 2514 مشاهدهٔ ورودی و 2261 مشاهدهٔ out-of-sample پس از پنجرهٔ 252روزه تولید شد. URL، checksum فایل منبع (`c4c9…b301c`)، checksum دادهٔ مشتق‌شده، قاعدهٔ تبدیل و ستون‌ها در `22_Experiments/data/french_10_industries_2016_2025_metadata.json` ثبت شده‌اند.

با `rebalance_period=21` و `transaction_cost_bps=10`، output runner برای MVO، HRP و risk parity تولید شد. در همین fixture و همین تنظیمات، MVO بالاترین `sharpe_zero_rf` محاسبه‌شده (`0.7848`) را داشت، در حالی که risk parity کمترین turnover میانگین (`0.0311`) را داشت؛ HRP و MVO به‌ترتیب turnover `0.0764` و `0.4618` داشتند. این یک مشاهدهٔ exploratory، وابسته به proxy، پنجره، هزینهٔ فرضی، long-only constraint و پیاده‌سازی سادهٔ runner است؛ نه evidence پایداری، نه recommendation و نه claim عملکرد قابل‌سرمایه‌گذاری.

برای تکرار: ابتدا `import_french_industries.py` را بر ZIP ثبت‌شده اجرا کنید، سپس `run_allocation_experiment.py` را با `french_industries_config.json` اجرا کنید. خروجی run در `22_Experiments/results/experiment_001_french_2016_2025.json` نگه‌داری می‌شود.

## Sensitivity record — 2026-08-23

چهار سناریوی pre-registered روی همان proxyها اجرا شد: baseline (`window=252`, cost=10bps)، short window (`126`, 10bps)، long window/high cost (`504`, 25bps) و high cost (`252`, 50bps). جدول، فقط نتایج محاسبه‌شدهٔ runner را خلاصه می‌کند:

| Scenario | Method | Sharpe (zero-Rf) | Average turnover | Max drawdown |
|---|---|---:|---:|---:|
| baseline | MVO | 0.785 | 0.462 | -31.7% |
| baseline | HRP | 0.641 | 0.076 | -34.6% |
| baseline | Risk parity | 0.714 | 0.031 | -35.6% |
| short window | MVO | 0.752 | 0.641 | -33.3% |
| short window | HRP | 0.629 | 0.131 | -33.2% |
| short window | Risk parity | 0.720 | 0.050 | -35.3% |
| long window / 25bps | MVO | 0.538 | 0.354 | -33.0% |
| long window / 25bps | HRP | 0.531 | 0.055 | -34.2% |
| long window / 25bps | Risk parity | 0.619 | 0.023 | -36.1% |
| 50bps | MVO | 0.644 | 0.462 | -31.9% |
| 50bps | HRP | 0.615 | 0.076 | -34.7% |
| 50bps | Risk parity | 0.704 | 0.031 | -35.6% |

در این grid محدود، MVO در baseline و short window بالاترین Sharpe محاسبه‌شده را دارد، اما risk parity در دو سناریوی هزینهٔ بالاتر/پنجرهٔ بلندتر بالاتر است. بنابراین ranking نسبت به فرض‌ها پایدار نیست؛ risk parity فقط turnover بسیار پایین‌تری دارد. این مشاهده با توجه به proxyها، period، cost model ساده، long-only normalization و انتخاب سناریو **پایداری عمومی یا برتری سرمایه‌گذاری را اثبات نمی‌کند**. artifactهای raw و checksumها در `22_Experiments/results/` نگه‌داری می‌شوند.

## Universe sensitivity — 30 industry proxies

همان pipeline با `30 Industry Portfolios` رسمی French، همان بازه و همان two cost scenarios اجرا شد. metadata این universe URL و checksum (`ca3d…bff8`) را در `22_Experiments/data/french_30_industries_2016_2025_metadata.json` نگه می‌دارد.

| Universe / cost | Method | Sharpe (zero-Rf) | Average turnover | Max drawdown |
|---|---|---:|---:|---:|
| 30 industries / 10bps | MVO | 0.736 | 0.491 | -37.7% |
| 30 industries / 10bps | HRP | 0.643 | 0.103 | -35.6% |
| 30 industries / 10bps | Risk parity | 0.653 | 0.037 | -37.0% |
| 30 industries / 50bps | MVO | 0.593 | 0.491 | -37.8% |
| 30 industries / 50bps | HRP | 0.610 | 0.103 | -35.7% |
| 30 industries / 50bps | Risk parity | 0.641 | 0.037 | -37.0% |

برای universe ۳۰تایی نیز MVO در baseline Sharpe محاسبه‌شدهٔ بالاتری دارد، ولی risk parity در سناریوی 50bps بالاتر است. بنابراین تغییر universe و cost همچنان ranking را جابه‌جا می‌کند. این فقط evidence حساسیت در این proxyهای تاریخی است و از آن نباید ادعای causal، investability یا برتری پایدار استنتاج کرد.

## Nonlinear implementation-cost sensitivity

با اتکا به [[Market Impact]] و `SRC-035`، runner اکنون علاوه بر هزینهٔ flat، جزء شفاف `impact_cost_bps × turnover²` را فقط در روز rebalance کسر می‌کند. سناریوی ثبت‌شده `flat=10bps` و `impact=25bps` است؛ این مقدار calibration بازار نیست و صرفاً یک stress proxy است.

| Universe | Method | Flat-only Sharpe | Flat + quadratic-impact Sharpe | Turnover |
|---|---|---:|---:|---:|
| 10 industries | MVO | 0.785 | 0.733 | 0.462 |
| 10 industries | HRP | 0.641 | 0.637 | 0.076 |
| 10 industries | Risk parity | 0.714 | 0.712 | 0.031 |
| 30 industries | MVO | 0.736 | 0.687 | 0.491 |
| 30 industries | HRP | 0.643 | 0.639 | 0.103 |
| 30 industries | Risk parity | 0.653 | 0.651 | 0.037 |

در این stress proxy، افت metric برای MVO بزرگ‌تر است که با turnover بالاتر آن سازگار است، اما MVO در همین شدت impact هنوز Sharpe محاسبه‌شدهٔ بالاتری دارد. مدل غیرخطی صرفاً hypothesis-testing infrastructure است؛ بدون calibration به market/venue/size نمی‌توان آن را هزینهٔ واقعی یا evidence برتری روش دانست.

## Status

`preliminary`; smoke test و یک اجرای exploratory با proxyهای French و sensitivity grid ثبت شده‌اند. نتیجهٔ تأییدشده با universe investable، corporate actions، هزینهٔ بازار واقعی، مجوز محصولی و replication مستقل هنوز تولید نشده است.

تمام artifactهای فعلی، علاوه بر config و metricها، `input_sha256`، `config_sha256`، `runner_sha256` و فهرست assetها را ثبت می‌کنند؛ بنابراین بازتولید هر output باید هم در داده و هم در کد runner منطبق باشد.

همهٔ datasetهای این آزمایش باید از `validate_dataset_manifests.py` عبور کنند. manifestهای فعلی French از نظر hash/schema معتبرند، اما `license_status: not_verified_for_commercial_use` و `investability: false` دارند؛ بنابراین فقط برای exploration پژوهشی استفاده می‌شوند.
