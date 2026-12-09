---
title: Splunk Cloud Platform和Splunk Enterprise 信息泄露漏洞
cve: ''
severity: 中危
type: 敏感信息泄露
vendor: splunk
product: Splunk
published: '2025-03-30'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/2Qck3o0o0NQbnKU7dp9Vv3moNCH4N5ZdcA4PMz1G-qEld7uy83bkhvu3b68LVnBYbWGXJfitrPcjkZ2Opi9HCyA_8HbbzQ_hcQth2tXWpDivaA
references:
- https://www.knowsafe.com/ti/info/0/1003385
- https://www.hkcert.org/tc/security-bulletin/splunk-products-multiple-vulnerabilities_20251204
- https://advisory.splunk.com/advisories/SVD-2026-0304
- https://advisory.splunk.com/advisories/SVD-2026-0209
- https://avd.aliyun.com/detail?id=AVD-2026-20165
- https://www.sentinelone.com/vulnerability-database/cve-2026-20165/
- https://www.sentinelone.com/vulnerability-database/cve-2026-20164/
- https://advisory.splunk.com/advisories/SVD-2025-1102
- https://www.nsfocus.net/vulndb/118828
- https://advisory.splunk.com/
---

# Splunk Cloud Platform和Splunk Enterprise 信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/2Qck3o0o0NQbnKU7dp9Vv3moNCH4N5ZdcA4PMz1G-qEld7uy83bkhvu3b68LVnBYbWGXJfitrPcjkZ2Opi9HCyA_8HbbzQ_hcQth2tXWpDivaA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：敏感信息泄露
- **影响产品**：Splunk
- **收录日期**：2025-03-30
- **PoC 状态**：Not yet public

## 描述

Splunk Cloud Platform和Splunk Enterprise都是美国Splunk公司的产品。Splunk Cloud Platform是一个强大的数据收集、处理和分析服务。Splunk Enterprise是一套数据收集分析软件。 Splunk Cloud Platform和Splunk Enterprise存在信息泄露漏洞，该漏洞源于低权限用户可利用高权限用户的权限运行保存的搜索，从而绕过SPL安全防护。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.knowsafe.com/ti/info/0/1003385
- https://www.hkcert.org/tc/security-bulletin/splunk-products-multiple-vulnerabilities_20251204
- https://advisory.splunk.com/advisories/SVD-2026-0304
- https://advisory.splunk.com/advisories/SVD-2026-0209
- https://avd.aliyun.com/detail?id=AVD-2026-20165
- https://www.sentinelone.com/vulnerability-database/cve-2026-20165/
- https://www.sentinelone.com/vulnerability-database/cve-2026-20164/
- https://advisory.splunk.com/advisories/SVD-2025-1102
- https://www.nsfocus.net/vulndb/118828
- https://advisory.splunk.com/
