---
title: MongoDB Server 证书校验绕过漏洞
cve: ''
severity: 中危
type: 账户认证体系漏洞
vendor: mongodb
product: mongod
published: '2024-03-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/yx9bUhrjpUr_NZxNuCFQg6YkgyVFfP9X_RNOIxn-ry75MtHCVy4__5P7OGYoricFE3ZXokOgCnBUVNTOAW5-2U2_
references:
- https://cve.imfht.com/detail/CVE-2025-12893
- https://www.xtcaq.com/nd.jsp?id=8667
- https://www.nsfocus.net/vulndb/131920
- https://avd.aliyun.com/detail?id=AVD-2024-1351
- https://nvd.nist.gov/vuln/detail/CVE-2024-1351
- https://www.sentinelone.com/vulnerability-database/cve-2024-1351/
- https://hossted.com/knowledge-base/newsflash/data-management-and-analytics/database/mongodb-tls-certificate-validation-bypass-on-windows-and-apple-servers/
- https://www.nsfocus.net/vulndb/86172
- https://www.cnvd.org.cn/flaw/show/CNVD-2024-13539
- https://mongodb.ac.cn/resources/products/mongodb-security-bulletins
---

# MongoDB Server 证书校验绕过漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/yx9bUhrjpUr_NZxNuCFQg6YkgyVFfP9X_RNOIxn-ry75MtHCVy4__5P7OGYoricFE3ZXokOgCnBUVNTOAW5-2U2_) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：账户认证体系漏洞
- **影响产品**：mongod
- **收录日期**：2024-03-19
- **PoC 状态**：Not yet public

## 描述

MongoDB Server是美国MongoDB公司的一套开源的NoSQL数据库。该数据库提供面向集合的存储、动态查询、数据复制及自动故障转移等功能。 MongoDB Server存在安全漏洞，该漏洞源于未提供CAFile和clusterCAFile时，服务器会跳过对等证书验证。受影响的产品和版本：MongoDB Server 7.0.5及之前的7.0版本，6.0.13及之前的6.0版本，5.0.24及之前的5.0版本，4.4.28及之前的4.4版本。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cve.imfht.com/detail/CVE-2025-12893
- https://www.xtcaq.com/nd.jsp?id=8667
- https://www.nsfocus.net/vulndb/131920
- https://avd.aliyun.com/detail?id=AVD-2024-1351
- https://nvd.nist.gov/vuln/detail/CVE-2024-1351
- https://www.sentinelone.com/vulnerability-database/cve-2024-1351/
- https://hossted.com/knowledge-base/newsflash/data-management-and-analytics/database/mongodb-tls-certificate-validation-bypass-on-windows-and-apple-servers/
- https://www.nsfocus.net/vulndb/86172
- https://www.cnvd.org.cn/flaw/show/CNVD-2024-13539
- https://mongodb.ac.cn/resources/products/mongodb-security-bulletins
