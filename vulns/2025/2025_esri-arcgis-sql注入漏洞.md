---
title: Esri ArcGIS SQL注入漏洞
cve: ''
severity: 中危
type: SQL注入
vendor: ''
product: Esri ArcGIS
published: '2025-03-01'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/lpdEtUOg8BYItRlX0PnIWs-d3dfuh86cuCvDeszEwByJ4L5DAWYtLYoEgkCZp731B0ZPGA
references:
- https://nvd.nist.gov/vuln/detail/CVE-2025-57870
- https://www.esri.com/arcgis-blog/products/trust-arcgis/administration/arcgis-server-feature-services-security-patch
- https://avd.aliyun.com/detail?id=AVD-2024-51962
- https://www.cnvd.org.cn/flaw/show/CNVD-2025-05054
- https://cve.imfht.com/detail/CVE-2025-57870
- https://www.tenable.com/plugins/nessus/272044
- https://nvd.nist.gov/vuln/detail/CVE-2024-51962
- https://github.com/advisories/GHSA-gc6w-4mgp-mgjm
- https://support.esri.com/en-us/knowledge-base/arcgis-server-10-0-contains-a-blind-sql-injection-vulne-000011684
- https://www.exploit-db.com/exploits/38016
---

# Esri ArcGIS SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/lpdEtUOg8BYItRlX0PnIWs-d3dfuh86cuCvDeszEwByJ4L5DAWYtLYoEgkCZp731B0ZPGA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：SQL注入
- **影响产品**：Esri ArcGIS
- **收录日期**：2025-03-01
- **PoC 状态**：Not yet public

## 描述

Esri ArcGIS是Esri公司的一款功能强大的桌面 GIS 软件。 Esri ArcGIS Monitor 2023.0至2024.x版本存在SQL注入漏洞，该漏洞源于允许低权限用户读取有限数据库模式信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2025-57870
- https://www.esri.com/arcgis-blog/products/trust-arcgis/administration/arcgis-server-feature-services-security-patch
- https://avd.aliyun.com/detail?id=AVD-2024-51962
- https://www.cnvd.org.cn/flaw/show/CNVD-2025-05054
- https://cve.imfht.com/detail/CVE-2025-57870
- https://www.tenable.com/plugins/nessus/272044
- https://nvd.nist.gov/vuln/detail/CVE-2024-51962
- https://github.com/advisories/GHSA-gc6w-4mgp-mgjm
- https://support.esri.com/en-us/knowledge-base/arcgis-server-10-0-contains-a-blind-sql-injection-vulne-000011684
- https://www.exploit-db.com/exploits/38016
