---
type: model
domain: risk-models
maturity: seed
importance: high
confidence: medium
created: 2026-08-23
updated: 2026-08-23
aliases: [Factor Risk Model]
tags: [risk, factors]
sources: [SRC-089]
related: [[Covariance Matrix]], [[Factor Investing MOC]], [[Barra PortfolioManager]], [[Model Risk]]
verification_status: unverified
---

# Factor Risk Model

## ایده

بازده یا ریسک دارایی را به factor exposureها و idiosyncratic component تجزیه می‌کند؛ در قالب ساده `r = Bf + ε` و covariance از factor و residual risk ساخته می‌شود.

## کاربرد

تفسیر exposure، risk attribution، scenario و optimization در universe بزرگ. ریسک اصلی: factor definition، missing exposures، instability و model error.

MSCI مدل‌های equity factor را برای decomposition exposure، risk و attribution توصیف می‌کند. این صفحهٔ provider، methodology کامل یا کیفیت factor data در هر universe را اثبات نمی‌کند.
