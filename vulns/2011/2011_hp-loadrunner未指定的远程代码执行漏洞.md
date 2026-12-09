---
title: HP LoadRunner未指定的远程代码执行漏洞
cve: ''
severity: 严重
type: 未授权访问
vendor: ''
product: HP LoadRunner
published: '2011-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/c_X6tb1Tk5S75cCpIpwMV-Jp2lkkJrIFDAadC4LRsMjGiZK4AqnDDuVSnEOfhtGabAzR7Ep9DJhEHcmq4Nc_UJAp3d6HQI7dzULdmQ
references:
- https://cve.imfht.com/detail/CVE-2011-0272
- https://www.nsfocus.net/vulndb/16305
- https://www.tenable.com/plugins/nessus/51812
- https://cve.imfht.com/detail/CVE-2013-4798
- https://zh-cn.tenable.com/plugins/nessus/59718
- https://nvd.nist.gov/vuln/detail/CVE-2010-1549
- https://www.zerodayinitiative.com/advisories/ZDI-10-080/
- https://support.hpe.com/hpesc/public/docDisplay?docId=hpesbgn03712en_us
- https://seclists.org/fulldisclosure/2011/Jan/317
- https://nvd.nist.gov/vuln/detail/CVE-2017-5789
---

# HP LoadRunner未指定的远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/c_X6tb1Tk5S75cCpIpwMV-Jp2lkkJrIFDAadC4LRsMjGiZK4AqnDDuVSnEOfhtGabAzR7Ep9DJhEHcmq4Nc_UJAp3d6HQI7dzULdmQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：未授权访问
- **影响产品**：HP LoadRunner
- **收录日期**：2011-01-19
- **PoC 状态**：Not yet public

## 描述

HP LoadRunner可在部署新的系统或升级之前检测性能瓶颈，以防范应用的性能问题。 HP LoadRunner在实现上存在安全漏洞，远程攻击者可利用此漏洞在受影响的应用程序中执行任意代码，造成拒绝服务。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cve.imfht.com/detail/CVE-2011-0272
- https://www.nsfocus.net/vulndb/16305
- https://www.tenable.com/plugins/nessus/51812
- https://cve.imfht.com/detail/CVE-2013-4798
- https://zh-cn.tenable.com/plugins/nessus/59718
- https://nvd.nist.gov/vuln/detail/CVE-2010-1549
- https://www.zerodayinitiative.com/advisories/ZDI-10-080/
- https://support.hpe.com/hpesc/public/docDisplay?docId=hpesbgn03712en_us
- https://seclists.org/fulldisclosure/2011/Jan/317
- https://nvd.nist.gov/vuln/detail/CVE-2017-5789
