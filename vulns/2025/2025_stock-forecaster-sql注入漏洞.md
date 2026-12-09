---
title: Stock-Forecaster SQL注入漏洞
cve: ''
severity: 中危
type: SQL注入
vendor: ''
product: Stock-Forecaster
published: '2025-02-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/dNMvCf3vfL5uhOBg3XB-rHVN8ne31TAFIhaNvIx0ukKKWZFkXR1p_mVQzhp5thcIVRky7i107B25
references:
- https://nvd.nist.gov/vuln/detail/CVE-2024-57178
- https://access.redhat.com/security/cve/cve-2024-57178
- https://cvefeed.io/vuln/detail/CVE-2024-57178
- https://strobes.co/vi/cve/CVE-2024-57178
---

# Stock-Forecaster SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/dNMvCf3vfL5uhOBg3XB-rHVN8ne31TAFIhaNvIx0ukKKWZFkXR1p_mVQzhp5thcIVRky7i107B25) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：SQL注入
- **影响产品**：Stock-Forecaster
- **收录日期**：2025-02-14
- **PoC 状态**：Not yet public

## 描述

Stock-Forecaster是是一个基于人工智能的股票预测工具，旨在帮助投资者和交易者做出更明智的决策。 Stock-Forecaster 01-04-2020版本存在SQL注入漏洞，该漏洞源于portofolio接口的stock-symbol参数未过滤输入，导致SQL注入攻击。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2024-57178
- https://access.redhat.com/security/cve/cve-2024-57178
- https://cvefeed.io/vuln/detail/CVE-2024-57178
- https://strobes.co/vi/cve/CVE-2024-57178
