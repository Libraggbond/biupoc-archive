---
title: Adobe DNG Software Development Kit DecodeImage越界读取漏洞
cve: ''
severity: 中危
type: Code-execution
vendor: adobe
product: Adobe DNG Software Development Kit
published: '2024-04-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/agpz2BR1o-fCL-aubF7BtB-_XTGn75sQGAmjZeAlppmujv4XUsIsYJWkgOk5FlGJ9hGg2Neda7kU_He1FKxdPzNwglqj5mdP9180QwLUkSJbJw_TwInl
references:
- https://helpx.adobe.com/security/products/dng-sdk/apsb26-23.html
- https://project-zero.issues.chromium.org/issues/42451110
- https://www.snort.org/advisories/talos-rules-2024-07-03
- https://nvd.nist.gov/vuln/detail/CVE-2020-9622
- https://www.bleepingcomputer.com/news/security/adobe-fixes-critical-vulnerabilities-in-acrobat-reader-and-dng-sdk/
- https://avd.aliyun.com/detail?id=AVD-2020-9623
- https://www.cnvd.org.cn/flaw/show/CNVD-2020-38193
- https://www.juniper.net/us/en/threatlabs/ips-signatures/detail.HTTP:STC:IMG:ADOBE-DNG-SDK-OOBR.html
---

# Adobe DNG Software Development Kit DecodeImage越界读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/agpz2BR1o-fCL-aubF7BtB-_XTGn75sQGAmjZeAlppmujv4XUsIsYJWkgOk5FlGJ9hGg2Neda7kU_He1FKxdPzNwglqj5mdP9180QwLUkSJbJw_TwInl) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：Code-execution
- **影响产品**：Adobe DNG Software Development Kit
- **收录日期**：2024-04-11
- **PoC 状态**：Not yet public

## 描述

Adobe DNG中存在越界读取漏洞，该漏洞是由于应用对DNG文件中的JPEG内容处理不当导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://helpx.adobe.com/security/products/dng-sdk/apsb26-23.html
- https://project-zero.issues.chromium.org/issues/42451110
- https://www.snort.org/advisories/talos-rules-2024-07-03
- https://nvd.nist.gov/vuln/detail/CVE-2020-9622
- https://www.bleepingcomputer.com/news/security/adobe-fixes-critical-vulnerabilities-in-acrobat-reader-and-dng-sdk/
- https://avd.aliyun.com/detail?id=AVD-2020-9623
- https://www.cnvd.org.cn/flaw/show/CNVD-2020-38193
- https://www.juniper.net/us/en/threatlabs/ips-signatures/detail.HTTP:STC:IMG:ADOBE-DNG-SDK-OOBR.html
