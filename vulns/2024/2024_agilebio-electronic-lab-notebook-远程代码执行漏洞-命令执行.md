---
title: AgileBio Electronic Lab Notebook 远程代码执行漏洞(命令执行)
cve: ''
severity: 高危
type: Code-execution
vendor: ''
product: AgileBio Electronic Lab Notebook
published: '2024-03-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/LWIuTfrVQ-FYq394d5LJVbgPrSjJVKzi5MDW5Bb2vE_BSSXPzW6I0oIIxNE8X3c6kJ6xoGu4lVyvYzI1jeXHct2ATDO-1tSrideTngvERTIK8ApNbFmsTPqbx9zWFg
references:
- https://www.exploit-db.com/exploits/51307
- https://github.com/advisories/GHSA-rrh8-crj8-rjwr
- https://nvd.nist.gov/vuln/detail/CVE-2023-24217
- https://cve.imfht.com/detail/CVE-2023-24217
- https://labcollector.com/682/
---

# AgileBio Electronic Lab Notebook 远程代码执行漏洞(命令执行)

> 数据来源：[BiuPoC](https://poc.biu.life/ti/LWIuTfrVQ-FYq394d5LJVbgPrSjJVKzi5MDW5Bb2vE_BSSXPzW6I0oIIxNE8X3c6kJ6xoGu4lVyvYzI1jeXHct2ATDO-1tSrideTngvERTIK8ApNbFmsTPqbx9zWFg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：Code-execution
- **影响产品**：AgileBio Electronic Lab Notebook
- **收录日期**：2024-03-14
- **PoC 状态**：Not yet public

## 描述

AgileBio Electronic Lab Notebook是AgileBio Electronic公司的一款编辑器。 该应用v4.234版本存在远程代码执行漏洞。此漏洞是由于系统对contact_name参数缺乏校验导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.exploit-db.com/exploits/51307
- https://github.com/advisories/GHSA-rrh8-crj8-rjwr
- https://nvd.nist.gov/vuln/detail/CVE-2023-24217
- https://cve.imfht.com/detail/CVE-2023-24217
- https://labcollector.com/682/
