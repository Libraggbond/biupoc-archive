---
title: Esri ArcGIS Server SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: Esri ArcGIS
published: '2025-03-06'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/6fXJ5QfzYHYEGcf7SOc0EfaAE0YsATUeYq-l-7JjEpzh3fVDQtdfENhJmaeLJIIhiMAd-Xc9JwnR9jg
references:
- https://nvd.nist.gov/vuln/detail/CVE-2025-57870
- https://www.esri.com/arcgis-blog/products/trust-arcgis/administration/arcgis-server-feature-services-security-patch
- https://avd.aliyun.com/detail?id=AVD-2024-51962
- https://www.cnvd.org.cn/flaw/show/CNVD-2025-05054
- https://cve.imfht.com/detail/CVE-2025-57870
- https://www.tenable.com/plugins/nessus/272044
- https://nvd.nist.gov/vuln/detail/CVE-2021-29099
- https://www.cnvd.org.cn/flaw/show/CNVD-2021-40549
- https://github.com/advisories/GHSA-gc6w-4mgp-mgjm
- https://www.sentinelone.com/vulnerability-database/cve-2025-57870
- https://support.esri.com/zh-cn/patches-updates/2021/arcgis-server-security-2021-update-1-patch-7879
- https://www.exploit-db.com/exploits/38016
---

# Esri ArcGIS Server SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/6fXJ5QfzYHYEGcf7SOc0EfaAE0YsATUeYq-l-7JjEpzh3fVDQtdfENhJmaeLJIIhiMAd-Xc9JwnR9jg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：Esri ArcGIS
- **收录日期**：2025-03-06
- **PoC 状态**：Not yet public

## 描述

Esri ArcGIS Server是Esri公司的一个面向Web的可用于提供地理位置服务的企业级软件平台。 Esri ArcGIS Server存在SQL注入漏洞，该漏洞源于SQL注入，可能导致远程认证攻击者修改列属性。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2025-57870
- https://www.esri.com/arcgis-blog/products/trust-arcgis/administration/arcgis-server-feature-services-security-patch
- https://avd.aliyun.com/detail?id=AVD-2024-51962
- https://www.cnvd.org.cn/flaw/show/CNVD-2025-05054
- https://cve.imfht.com/detail/CVE-2025-57870
- https://www.tenable.com/plugins/nessus/272044
- https://nvd.nist.gov/vuln/detail/CVE-2021-29099
- https://www.cnvd.org.cn/flaw/show/CNVD-2021-40549
- https://github.com/advisories/GHSA-gc6w-4mgp-mgjm
- https://www.sentinelone.com/vulnerability-database/cve-2025-57870
- https://support.esri.com/zh-cn/patches-updates/2021/arcgis-server-security-2021-update-1-patch-7879
- https://www.exploit-db.com/exploits/38016
