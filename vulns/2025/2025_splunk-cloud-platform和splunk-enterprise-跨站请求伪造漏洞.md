---
title: Splunk Cloud Platform和Splunk Enterprise 跨站请求伪造漏洞
cve: ''
severity: 中危
type: CSRF
vendor: splunk
product: Splunk
published: '2025-03-30'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/uatwRhOFQX1yb1zwBKbH08ZtEPtxqjT1e-J4C4DXxwUaZ0xmrjEYQrUM1Yj-ZCApAVQdSTfRHsvKLmkXO957Drv_3FtEPLkH4KCjvXF-NGPVWT-GLmbERQ
references:
- https://advisory.splunk.com/advisories/SVD-2025-0704
- https://cve.imfht.com/detail/CVE-2025-20322
- https://avd.aliyun.com/detail?id=AVD-2025-20321
- https://www.knowsafe.com/ti/info/0/998268
- https://nvd.nist.gov/vuln/detail/CVE-2025-20322
- https://advisory.splunk.com/advisories/SVD-2025-0705
- https://www.tenablecloud.cn/plugins/nessus/241435
- https://cert.kenet.or.ke/cve-2025-20321-splunk-enterprise-csrf-vulnerability-search-head-cluster
---

# Splunk Cloud Platform和Splunk Enterprise 跨站请求伪造漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/uatwRhOFQX1yb1zwBKbH08ZtEPtxqjT1e-J4C4DXxwUaZ0xmrjEYQrUM1Yj-ZCApAVQdSTfRHsvKLmkXO957Drv_3FtEPLkH4KCjvXF-NGPVWT-GLmbERQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：CSRF
- **影响产品**：Splunk
- **收录日期**：2025-03-30
- **PoC 状态**：Not yet public

## 描述

Splunk Cloud Platform和Splunk Enterprise都是美国Splunk公司的产品。Splunk Cloud Platform是一个强大的数据收集、处理和分析服务。Splunk Enterprise是一套数据收集分析软件。 Splunk Cloud Platform和Splunk Enterprise存在跨站请求伪造漏洞，该漏洞源于低权限用户可能通过CSRF更改KVStore维护模式状态。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://advisory.splunk.com/advisories/SVD-2025-0704
- https://cve.imfht.com/detail/CVE-2025-20322
- https://avd.aliyun.com/detail?id=AVD-2025-20321
- https://www.knowsafe.com/ti/info/0/998268
- https://nvd.nist.gov/vuln/detail/CVE-2025-20322
- https://advisory.splunk.com/advisories/SVD-2025-0705
- https://www.tenablecloud.cn/plugins/nessus/241435
- https://cert.kenet.or.ke/cve-2025-20321-splunk-enterprise-csrf-vulnerability-search-head-cluster
