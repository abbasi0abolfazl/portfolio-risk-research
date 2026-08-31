---
type: concept
domain: asset-classes
maturity: developing
importance: high
confidence: high
created: 2026-08-31
updated: 2026-08-31
aliases: [Islamic Treasury Bills, Akhza, اسناد خزانه اسلامی, اخزا]
tags: [iran, fixed-income, treasury-bills, yield-curve, risk-free-proxy]
sources: [SRC-069, SRC-159]
related: [[Iran Fixed Income]], [[Iran Financial Markets MOC]], [[Fixed Income]], [[Government Bonds]], [[Interest-Rate Risk]], [[Valuation]]
verification_status: verified
---

# اسناد خزانه اسلامی (اخزا) - Iran Islamic Treasury Bills

## ماهیت و ساختار ابزار

اسناد خزانه اسلامی (با نماد اختصاری «اخزا») اوراق بهادار با نام دولتی هستند که دولت ایران برای تسویه مطالبات پیمانکاران و طلبکاران غیردولتی منتشر می‌کند. این اوراق فاقد کوپن سود میان‌دوره‌ای (Zero-Coupon) بوده و با قیمت تنزیل‌شده کمتر از ارزش اسمی (۱,۰۰۰,۰۰۰ ریال) در فرابورس ایران معامله می‌شوند و در تاریخ سررسید، ارزش اسمی کامل توسط خزانه‌داری کل کشور پرداخت می‌شود. [[Source Ledger]] SRC-159.

## نقش در مهندسی پورتفوی و کشف نرخ بازدهی

- **شاخص نرخ بازده بدون ریسک محلی (Local Risk-Free Rate Proxy)**: به دلیل تضمین بازپرداخت توسط وزارت امور اقتصادی و دارایی، نرخ بازده تا سررسید (YTM) اخزا به عنوان نرخ بدون ریسک در محاسبات ارزش‌گذاری ([[Valuation]]) و بهینه‌سازی سبدها در بازار ایران استفاده می‌شود:
  $$YTM = \left( \frac{F}{P} \right)^{\frac{365}{t}} - 1$$
  که در آن $F$ ارزش اسمی، $P$ قیمت فعلی معامله، و $t$ تعداد روزهای باقیمانده تا سررسید است.
- **ترسیم منحنی بازدهی بدهی (Sovereign Yield Curve)**: پراکندگی سررسیدهای مختلف اخزا (از چند ماه تا سه سال) ساختار زمانی نرخ بهره (Term Structure of Interest Rates) را در اقتصاد ایران شکل می‌دهد.

## ریسک‌ها و محدودیت‌ها

- ریسک نرخ بهره ([[Interest-Rate Risk]]): با تغییر انتظارات تورمی و انقباض نقدینگی، قیمت بازاری اوراق افت می‌کند.
- ریسک نقدشوندگی ([[Liquidity Risk]]) و نوسان اسپرد خرید-فروش در دوره‌های فشار نقدینگی بانکی.
