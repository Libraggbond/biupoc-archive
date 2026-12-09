---
title: 'ecology-v8-sqli: Ecology 8 - SQL Injection'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Ecology 8
published: '2025-08-01'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/bR_uzjJ5C6Q5qx8sW__hEIJPJqRXNSXaS5DphA3V3lTM2GFO466tLdcgOZTvT_he5RG1D95KDdpKIeZPJOQ
references:
- https://github.com/0xmaximus/final_freaking_nuclei_templates/blob/main/ecology-v8-sqli.yaml
- https://github.com/projectdiscovery/nuclei-templates/issues/5212
- https://vulncheck.com/advisories/fanwei-ecology-sql-injection
- https://github.com/advisories/GHSA-3464-wq8g-r9gp
- https://medium.com/@ekmgoorloutz26085/critical-sql-injection-vulnerability-in-weaver-e-cology-oa-what-you-need-to-know-8a48e1dfea4e
- https://dev.to/sharon_42e16b8da44dabde6d/critical-sql-injection-flaw-found-in-e-cology-rce-possible-3k75
---

# ecology-v8-sqli: Ecology 8 - SQL Injection

> 数据来源：[BiuPoC](https://poc.biu.life/ti/bR_uzjJ5C6Q5qx8sW__hEIJPJqRXNSXaS5DphA3V3lTM2GFO466tLdcgOZTvT_he5RG1D95KDdpKIeZPJOQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Ecology 8
- **收录日期**：2025-08-01
- **PoC 状态**：Not yet public

## 描述

Ecology 8 contains a SQL injection vulnerability via a GET request. An attacker can possibly obtain sensitive information from a database, modify data, and execute unauthorized administrative operations in the context of the affected site.

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/0xmaximus/final_freaking_nuclei_templates/blob/main/ecology-v8-sqli.yaml
- https://github.com/projectdiscovery/nuclei-templates/issues/5212
- https://vulncheck.com/advisories/fanwei-ecology-sql-injection
- https://github.com/advisories/GHSA-3464-wq8g-r9gp
- https://medium.com/@ekmgoorloutz26085/critical-sql-injection-vulnerability-in-weaver-e-cology-oa-what-you-need-to-know-8a48e1dfea4e
- https://dev.to/sharon_42e16b8da44dabde6d/critical-sql-injection-flaw-found-in-e-cology-rce-possible-3k75
