---
type: concept
domain: performance
maturity: developing
importance: high
confidence: medium
created: 2026-08-23
updated: 2026-08-23
aliases: [Portfolio Benchmarking]
tags: [performance, benchmark, attribution]
sources: [SRC-033, SRC-037]
related: [[Portfolio Performance]], [[Active Management]], [[Passive Management]], [[Tracking Error]], [[Information Ratio]], [[Brinson Attribution]], [[Factor Attribution]], [[Investment Objectives]]
verification_status: unverified
---

# Benchmarking

## Definition

benchmarking یعنی سنجش عملکرد، risk و mandate یک portfolio در برابر reference مناسب و ازپیش‌تعریف‌شده. benchmark می‌تواند index، policy portfolio، peer group یا liability-aware reference باشد؛ انتخاب آن بخشی از design است، نه یک تصمیم پسینی برای زیباترشدن return.

## Evaluation chain

`Mandate/objective → benchmark rules and investability → return/risk comparison → cost/tax/constraints → attribution → governance review`.

`SRC-033` کاربرد عملی tracking error، information ratio و risk-adjusted comparison را توضیح می‌دهد و `SRC-037` یک framework attribution برای تفکیک allocation، timing و selection فراهم می‌کند. هیچ‌کدام تضمین نمی‌کنند که benchmark هر portfolio مناسب، investable یا کامل است.

## Limitations

benchmark نامتناسب می‌تواند active/passive نتیجه‌گیری را منحرف کند، مخصوصاً در private/illiquid assets، currency-hedged mandates، tax-aware portfolios یا زمانی که pricing lag دارد. index methodology، reconstitution، currency، fees و availability باید کنار metricها ثبت شوند.

## Commercial relevance

یک analytics product باید benchmark definition/version، mapping دارایی‌ها، data lineage و attribution boundary را نگه دارد؛ فقط نمایش relative return برای تصمیم حرفه‌ای کافی نیست.
