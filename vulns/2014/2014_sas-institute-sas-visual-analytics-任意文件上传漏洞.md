---
title: SAS Institute SAS Visual Analytics 任意文件上传漏洞
cve: ''
severity: 中危
type: 远程代码执行
vendor: ''
product: SAS Visual Analytics
published: '2014-08-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/i8kQRw64elmYGf5B_UAT29R8TqkyMzavmd-X-PgaMWCl5O9Mn2oh3ezhut7ZZ_y2InFgU3g_-JjcYpEg5hgINCxVP4iyTEUep2TdY9cCDGL36rd_
references:
- https://nvd.nist.gov/vuln/detail/CVE-2014-5454
- https://www.yisu.com/cve/53083.html
- https://zone.ci/aliyun/ali_nvd/192212.html
- http://support.sas.com/kb/70812
- https://github.com/advisories/GHSA-ffhh-56c8-8hpq
- https://cve.imfht.com/detail/CVE-2014-2216
- https://www.threatquarters.com/cves/CVE-2014-5454
- https://app.opencve.io/cve/?vendor=sas
- https://packetstormsecurity.com/files/127866/SAS-Visual-Analytics-6.4M1-Arbitrary-File-Upload.html
---

# SAS Institute SAS Visual Analytics 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/i8kQRw64elmYGf5B_UAT29R8TqkyMzavmd-X-PgaMWCl5O9Mn2oh3ezhut7ZZ_y2InFgU3g_-JjcYpEg5hgINCxVP4iyTEUep2TdY9cCDGL36rd_) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：远程代码执行
- **影响产品**：SAS Visual Analytics
- **收录日期**：2014-08-26
- **PoC 状态**：Not yet public

## 描述

SAS Institute SAS Visual Analytics是美国SAS Institute公司的一套可视化分析解决方案。该方案提供大数据分析功能，能够快速检索所有数据，并执行分析计算和呈现可视结果。 SAS Institute SAS Visual Analytics 6.4M1版本的图片上传模块中存在任意文件上传漏洞。远程攻击者可通过上传可执行的扩展文件利用该漏洞执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2014-5454
- https://www.yisu.com/cve/53083.html
- https://zone.ci/aliyun/ali_nvd/192212.html
- http://support.sas.com/kb/70812
- https://github.com/advisories/GHSA-ffhh-56c8-8hpq
- https://cve.imfht.com/detail/CVE-2014-2216
- https://www.threatquarters.com/cves/CVE-2014-5454
- https://app.opencve.io/cve/?vendor=sas
- https://packetstormsecurity.com/files/127866/SAS-Visual-Analytics-6.4M1-Arbitrary-File-Upload.html
