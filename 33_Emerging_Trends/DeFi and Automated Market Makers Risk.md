---
type: trend
domain: risk-management
maturity: developing
importance: medium
confidence: medium
created: 2026-08-31
updated: 2026-08-31
aliases: [AMM Risk, DeFi Liquidity Pools, Decentralized Finance Risk]
tags: [trend, defi, amm, cryptoassets, liquidity-risk]
sources: [SRC-120, SRC-147]
related: [[Cryptoassets]], [[Stablecoins]], [[Market Microstructure MOC]], [[Order Book]], [[Liquidity Risk]]
verification_status: unverified
---

# DeFi and Automated Market Makers Risk

## سازوکار بازارسازان خودکار (AMM)

در امور مالی غیرمتمرکز (DeFi)، صرافی‌های غیرمتمرکز به جای دفتر سفارشات سنتی ([[Order Book]]) از استخرهای نقدشوندگی با فرمول‌های ریاضی قطعی (مانند مدل حاصل‌ضرب ثابت $x \cdot y = k$ در Uniswap) و نقدشوندگی متمرکز (Concentrated Liquidity) برای تعیین قیمت و انجام مبادلات استفاده می‌کنند.

## ریسک‌های ساختاری برای مدیران سرمایه‌گذاری

1. **زیان ناپایدار (Impermanent Loss)**: زیان ناشی از تغییر قیمت نسبی دارایی‌ها در استخر نسبت به نگهداری ساده آن دارایی‌ها خارج از استخر.
2. **ریسک پیش‌دستی و ارزش قابل‌استخراج ماینر (MEV / Sandwich Attacks)**: بهره‌برداری ربات‌های آربیتراژ از ترتیب تراکنش‌ها در استخر حافظه بلاک‌چین (Mempool) که منجر به لغزش قیمتی شدید برای معامله‌گران عادی می‌شود.
3. **ریسک قرارداد هوشمند و قابلیت ترکیب (Composability Risk)**: آسیب‌پذیری‌های امنیتی در کد یا شکست پروتکل‌های وابسته که می‌تواند به تخلیه آنی نقدشوندگی استخرها منجر شود.

## ارزیابی و وضعیت

پژوهش در خصوص یکپارچه‌سازی نقدشوندگی متمرکز AMM با سبدهای چنددارایی در مراحل اولیه و مشروط به وضوح چارچوب‌های مقرراتی و ارزیابی ریسک است.
