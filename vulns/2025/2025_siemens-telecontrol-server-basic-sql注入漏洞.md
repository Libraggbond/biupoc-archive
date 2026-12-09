---
title: Siemens TeleControl Server Basic SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: Siemens TeleControl Server Basic
published: '2025-04-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/CgbY_gxDSRq847wMs71v2Po-bnZFm0wOZnxD2MdVsVgPgpCwlukY66XLnSwTW8BCG2bzC27Stjshx-hZwVvBhsJ--0IJ_2Uopw
references:
- https://cert-portal.siemens.com/productcert/html/ssa-443402.html
- https://avd.aliyun.com/detail?id=AVD-2025-32867
- https://www.cnvd.org.cn/flaw/show/CNVD-2025-08601
- https://www.anquanke.com/post/id/306664
- https://cve.circl.lu/vuln/cnvd-2025-08363
- https://cve.imfht.com/detail/CVE-2025-27540
- https://www.nsfocus.net/vulndb/123304
- https://www.cnvd.org.cn/flaw/show/CNVD-2025-08617
- https://nvd.nist.gov/vuln/detail/CVE-2025-32859
- https://www.zerodayinitiative.com/advisories/ZDI-25-384/
---

# Siemens TeleControl Server Basic SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/CgbY_gxDSRq847wMs71v2Po-bnZFm0wOZnxD2MdVsVgPgpCwlukY66XLnSwTW8BCG2bzC27Stjshx-hZwVvBhsJ--0IJ_2Uopw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：Siemens TeleControl Server Basic
- **收录日期**：2025-04-19
- **PoC 状态**：Not yet public

## 描述

Siemens TeleControl Server Basic是德国西门子（Siemens）公司的一个工业远程控制器。 Siemens TeleControl Server Basic V3.1.2.2之前版本存在SQL注入漏洞，该漏洞源于GetSettings方法存在SQL注入，可能导致绕过授权控制和执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cert-portal.siemens.com/productcert/html/ssa-443402.html
- https://avd.aliyun.com/detail?id=AVD-2025-32867
- https://www.cnvd.org.cn/flaw/show/CNVD-2025-08601
- https://www.anquanke.com/post/id/306664
- https://cve.circl.lu/vuln/cnvd-2025-08363
- https://cve.imfht.com/detail/CVE-2025-27540
- https://www.nsfocus.net/vulndb/123304
- https://www.cnvd.org.cn/flaw/show/CNVD-2025-08617
- https://nvd.nist.gov/vuln/detail/CVE-2025-32859
- https://www.zerodayinitiative.com/advisories/ZDI-25-384/
