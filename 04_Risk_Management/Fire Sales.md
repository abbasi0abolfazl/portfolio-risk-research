---
type: concept
domain: risk-management
subdomain: systemic-risk
maturity: developing
importance: high
confidence: medium
created: 2026-08-23
updated: 2026-08-23
aliases: [Fire Sale, Forced Asset Sales]
tags: [risk, systemic-risk, liquidity, deleveraging]
sources: [SRC-122]
related: [[Liquidity Spirals]], [[Market Liquidity]], [[Funding Liquidity]], [[Leverage]], [[Collateral]], [[Margin]], [[Systemic Risk]], [[Contagion]], [[Liquidity Crisis Scenario]], [[Stress Testing]]
verification_status: unverified
---

# Fire Sales

## Definition

فروش اجباری یا شتاب‌زدهٔ دارایی‌ها برای پاسخ به فشارِ leverage، funding، redemption یا محدودیت ترازنامه؛ فروش می‌تواند به‌واسطهٔ price impact به دارندگان دیگرِ همان دارایی زیان سرایتی منتقل کند.

## Evidence and method

SRC-122 چارچوبی برای سنجش آسیب‌پذیری aggregate نسبت به fire sale ارائه می‌کند. پیاده‌سازی مطالعه با داده‌های ترازنامهٔ بانک‌ها و داده‌های tri-party repoِ broker-dealerهای آمریکا، یک shock فرضی به بازده یا equity را در نظر می‌گیرد؛ افزایش leverage باعث فروش دارایی و بازپرداخت بدهی می‌شود و price impact فروش، زیانِ دور دوم برای دارندگان همان دارایی ایجاد می‌کند. گزارش رسمی فدرال رزرو نیویورک می‌گوید سرعت deleveraging و تمرکز دارایی‌های کم‌نقدشونده بخش بزرگی از افزایش vulnerability indexِ مطالعه تا ۲۰۰۸ را توضیح می‌دهند و contribution بانک‌ها با برخی سنجه‌های firm-specific systemic risk همبستگی پیش‌بینانه دارد.

## Portfolio and risk application

- سناریوی [[Liquidity Crisis Scenario]] باید حجم فروش، بازارپذیری دارایی، concentration holdings، افق liquidation و feedback به leverage/margin را صریح کند.
- نگهداری یک دارایی ظاهراً متنوع، اگر holdership یا funding مشترک باشد، لزوماً ریسک سرایتِ فروش را حذف نمی‌کند.
- معیار عملیاتی به دادهٔ holdings، leverage، price-impact و ساختار تأمین مالی همان universe نیاز دارد؛ نبود این داده‌ها باید به‌صورت limitation ثبت شود.

## Distinctions

[[Liquidity Spirals]] بر بازخورد میان funding و market liquidity در یک مدل تمرکز دارد. fire sale کانال فروش و price impact است که می‌تواند در آن چرخه یا در [[Contagion]] نقش داشته باشد. هر افت قیمت یا هر rebalance را نباید fire sale نامید.

## Limitations

SRC-122 یک طراحی و sample مشخصِ مالیِ آمریکا دارد. تعریف shock، rule تعدیل leverage، price-impact model و پوشش داده‌ها تعیین‌کننده‌اند؛ نتیجه را نباید به بازارهای دیگر، tokenها، صندوق‌ها یا پرتفوی شخصی تعمیم داد. این note وضعیت یا احتمال fire sale در ایران را نتیجه‌گیری نمی‌کند.

## Source boundary

SRC-122 برای روش، داده و یافته‌های گزارش‌شدهٔ Duarte–Eisenbach استفاده شده است. calibration عملی، backtest و تصمیم سرمایه‌گذاری به data lineage و protocol مستقل نیاز دارد.
