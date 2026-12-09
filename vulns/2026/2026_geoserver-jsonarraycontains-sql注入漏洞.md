---
title: GeoServer jsonArrayContains SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: geoserver
product: GeoServer
published: '2026-08-13 14:33:46'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/-Tl6W9wXjlcw5adMKg2VldsDox6AFCl01FwFOoJHz7SOkwh5NShKeH7f_vRZz_T6Hw4KPfnYwkhoNrdjABraFtXgXEo
references:
- https://github.com/geoserver/geoserver/security/advisories/GHSA-7g5f-wrx8-5ccf
- https://geoserver.org/vulnerability/2023/02/20/ogc-filter-injection.html
- https://medium.com/@knownsec404team/geoserver-sql-injection-vulnerability-analysis-cve-2023-25157-413c1f9818c3
- https://cn-sec.com/archives/1843135.html
- https://github.com/murataydemir/CVE-2023-25157-and-CVE-2023-25158
- https://cn-sec.com/archives/2928411.html
- https://cn-sec.com/archives/1865223.html
- https://cn-sec.com/archives/1978814.html
- https://security.snyk.io/vuln/SNYK-JAVA-ORGGEOSERVERCOMMUNITY-3329428
- https://cn-sec.com/archives/3325166.html
- https://www.secrss.com/articles/55512
- https://www.sentinelone.com/vulnerability-database/cve-2023-25157/
- https://cn-sec.com/archives/3206665.html
- https://infosecwriteups.com/cve-2023-25157-geoservers-sql-injection-vulnerabilities-0c875731bfb1
- https://stack.chaitin.com/techblog/detail/107
---

# GeoServer jsonArrayContains SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/-Tl6W9wXjlcw5adMKg2VldsDox6AFCl01FwFOoJHz7SOkwh5NShKeH7f_vRZz_T6Hw4KPfnYwkhoNrdjABraFtXgXEo) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：GeoServer
- **收录日期**：2026-08-13 14:33:46
- **PoC 状态**：Not yet public

## 描述

该漏洞存在于GeoServer的CQL过滤器处理逻辑中，源于`jsonArrayContains`函数在生成SQL查询时对用户输入缺乏有效过滤，导致攻击者可通过构造特制的CQL语句在PostGIS后端执行任意SQL代码。由于GeoServer数据库账户拥有较高权限，攻击者可进一步利用该漏洞实现文件读取和远程命令执行，从而造成服务器敏感信息泄露和系统被控等严重安全风险。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/geoserver/geoserver/security/advisories/GHSA-7g5f-wrx8-5ccf
- https://geoserver.org/vulnerability/2023/02/20/ogc-filter-injection.html
- https://medium.com/@knownsec404team/geoserver-sql-injection-vulnerability-analysis-cve-2023-25157-413c1f9818c3
- https://cn-sec.com/archives/1843135.html
- https://github.com/murataydemir/CVE-2023-25157-and-CVE-2023-25158
- https://cn-sec.com/archives/2928411.html
- https://cn-sec.com/archives/1865223.html
- https://cn-sec.com/archives/1978814.html
- https://security.snyk.io/vuln/SNYK-JAVA-ORGGEOSERVERCOMMUNITY-3329428
- https://cn-sec.com/archives/3325166.html
- https://www.secrss.com/articles/55512
- https://www.sentinelone.com/vulnerability-database/cve-2023-25157/
- https://cn-sec.com/archives/3206665.html
- https://infosecwriteups.com/cve-2023-25157-geoservers-sql-injection-vulnerabilities-0c875731bfb1
- https://stack.chaitin.com/techblog/detail/107
