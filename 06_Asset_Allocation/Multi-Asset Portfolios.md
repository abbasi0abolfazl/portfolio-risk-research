---
type: concept
domain: asset-allocation
maturity: developing
importance: high
confidence: medium
created: 2026-08-23
updated: 2026-08-23
aliases: [Multi-Asset Portfolio]
tags: [allocation, multi-asset, implementation]
sources: [SRC-001, SRC-099]
related: [[Asset Allocation]], [[Diversification]], [[Strategic Asset Allocation]], [[Risk Parity]], [[Liability-Driven Investing]], [[Portfolio Constraints]], [[Portfolio Rebalancing]], [[Commercial Landscape]]
verification_status: unverified
---

# Multi-Asset Portfolios

## Definition

یک multi-asset portfolio exposureها را میان بیش از یک asset class، region، factor یا strategy ترکیب می‌کند تا objective و risk budget تحت constraints مشخص دنبال شوند. نام «multi-asset» به‌تنهایی diversification مؤثر یا suitability را ثابت نمی‌کند.

## Construction chain

`Objectives/liabilities → eligible universe → risk/return/dependence assumptions → allocation → execution → monitoring/rebalance`.

`SRC-001` مبنای mean-variance و نقش covariance در ترکیب دارایی‌ها را فراهم می‌کند. `SRC-099` تنها نمونه‌ای از positioning عمومیِ یک عرضه‌کنندهٔ institutional را نشان می‌دهد که public/private، systematic/discretionary و client solutions را کنار هم دارد؛ evidence عملکرد یا implementation rule نیست.

## Risk and implementation

تنوع asset class ممکن است به‌خاطر common factor، regime shift، currency exposure، liquidity، leverage، collateral و هزینهٔ بازمتوازن‌سازی کاهش یابد. بنابراین weights باید همراه با [[Portfolio Constraints]]، data lineage و scenario/stress بررسی شوند، نه فقط با historical correlation.

## Commercial relevance

برای portfolio analytics، مسئلهٔ محصول فقط محاسبهٔ وزن نیست: instrument taxonomy، currency/calendar، valuation policy، corporate actions و look-through exposure باید قابل‌ردیابی باشند. اینکه این workflow برای segment مشخص ارزش پرداخت دارد، یک hypothesis تجاری است و در [[Commercial Landscape]] اثبات نشده است.

## Open question

چه حداقل data model و governanceای لازم است تا یک multi-asset portfolio در شرایط illiquid/private یا بازار محلی قابل‌گزارش و قابل‌آزمون باشد؟
