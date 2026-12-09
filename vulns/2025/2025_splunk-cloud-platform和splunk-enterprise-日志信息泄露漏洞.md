---
title: Splunk Cloud Platform和Splunk Enterprise 日志信息泄露漏洞
cve: ''
severity: 高危
type: 敏感信息泄露
vendor: splunk
product: Splunk
published: '2025-03-30'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/8jvK6IyHunkmPqQ6gFNM-NJe9tICcfZPPYnVhbP4Fh0f1Dkc71Imfco_B4aeNZXyAPld_iUfqFtBFWy78Ng7Eauq-9RPHyQvb6SI4hPxYHe3prenXcHuiA
references:
- https://avd.aliyun.com/detail?id=AVD-2026-20165
- https://advisory.splunk.com/advisories/SVD-2026-0304
- https://www.nsfocus.net/vulndb/122119
- https://advisory.splunk.com/advisories/SVD-2026-0303
- https://www.sentinelone.com/vulnerability-database/cve-2026-20164/
- https://avd.aliyun.com/detail?id=AVD-2026-20166
- https://advisory.splunk.com/advisories/SVD-2026-0305
---

# Splunk Cloud Platform和Splunk Enterprise 日志信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/8jvK6IyHunkmPqQ6gFNM-NJe9tICcfZPPYnVhbP4Fh0f1Dkc71Imfco_B4aeNZXyAPld_iUfqFtBFWy78Ng7Eauq-9RPHyQvb6SI4hPxYHe3prenXcHuiA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：敏感信息泄露
- **影响产品**：Splunk
- **收录日期**：2025-03-30
- **PoC 状态**：Not yet public

## 描述

Splunk Cloud Platform和Splunk Enterprise都是美国Splunk公司的产品。Splunk Cloud Platform是一个强大的数据收集、处理和分析服务。Splunk Enterprise是一套数据收集分析软件。 Splunk Cloud Platform和Splunk Enterprise存在日志信息泄露漏洞，该漏洞源于低权限用户可利用高权限用户的权限运行搜索，可能导致敏感信息泄露。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://avd.aliyun.com/detail?id=AVD-2026-20165
- https://advisory.splunk.com/advisories/SVD-2026-0304
- https://www.nsfocus.net/vulndb/122119
- https://advisory.splunk.com/advisories/SVD-2026-0303
- https://www.sentinelone.com/vulnerability-database/cve-2026-20164/
- https://avd.aliyun.com/detail?id=AVD-2026-20166
- https://advisory.splunk.com/advisories/SVD-2026-0305
