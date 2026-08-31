---
type: paper
domain: asset-allocation
maturity: developing
importance: high
confidence: high
created: 2026-08-31
updated: 2026-08-31
aliases: [Building Diversified Portfolios, Lopez de Prado 2016, HRP Paper]
tags: [paper, hrp, hierarchical-clustering, portfolio-optimization, machine-learning]
sources: [SRC-081, SRC-155]
related: [[HRP]], [[Asset Allocation MOC]], [[Mean-Variance Optimization]], [[Marcos Lopez de Prado]], [[Riskfolio-Lib]]
verification_status: verified
---

# Building Diversified Portfolios that Outperform Out of Sample - López de Prado (2016)

## مشخصات کتاب‌شناختی

López de Prado, Marcos (2016), *The Journal of Portfolio Management*, 42(4), 59–69. [[Source Ledger]] SRC-155.

## مسئله پژوهشی

بهینه‌سازی میانگین-واریانس کلاسیک مارکوویتز ([[Mean-Variance Optimization]]) نیازمند معکوس کردن ماتریس کواریانس ($\Sigma^{-1}$) است. در شرایطی که دارایی‌ها دارای همبستگی بالا هستند یا تعداد دارایی‌ها نسبت به مشاهدات بزرگ است، ماتریس بدحالت (Ill-conditioned) شده و نویزهای نمونه‌گیری در وزن‌های خروجی به شدت تقویت می‌شوند (Maximized Error).

## الگوریتم سه‌مرحله‌ای HRP

1. **خوشه‌بندی درختی (Tree Clustering)**: تبدیل ماتریس همبستگی به فاصله همبستگی $d_{i,j} = \sqrt{\frac{1}{2}(1 - \rho_{i,j})}$ و ساخت دندروگرام سلسله‌مراتبی.
2. **شبه‌قطری‌سازی (Quasi-Diagonalization)**: بازآرایی ردیف‌ها و ستون‌های ماتریس کواریانس به نحوی که دارایی‌های بسیار مشابه در کنار هم قرار گیرند.
3. **تخصیص بازگشتی دوگانه (Recursive Bisection)**: تخصیص وزن به زیرشاخه‌های درختی بر اساس واریانس معکوس بدون نیاز به معکوس‌سازی کل ماتریس.

## شواهد تجربی و کاربرد

- شبیه‌سازی‌های برون‌نمونه در مقاله نشان می‌دهند HRP در معیارهای نسبت شارپ، کنترل نوسان و کاهش دراودان نسبت به MVO و پارابولیک کلاسیک مقاوم‌تر است.
- در پکیج‌های [[Riskfolio-Lib]] و [[PyPortfolioOpt]] پیاده‌سازی شده است.
