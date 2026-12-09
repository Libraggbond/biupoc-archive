---
title: Android Qualcomm crypto驱动程序远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: ''
product: Qualcomm crypto驱动程序
published: '2016-11-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/JbcuIpsESS5nAbW6gWrMZLb0bn1Yj-8uXYPPyYAJpIX0Inn2wWnK-pkgztPh6pHfW-nKmkvJHfvhCZxdvQJdr6NJJ5IyqCazNDTnTkbVZlPsoow90nc
references:
- https://nvd.nist.gov/vuln/detail/CVE-2016-6725
- https://github.com/advisories/GHSA-334h-3w5w-cxp2
- https://www.cnvd.org.cn/flaw/show/CNVD-2017-01499
- https://cve.imfht.com/detail/CVE-2017-11056
- https://nvd.nist.gov/vuln/detail/CVE-2016-10230
- https://source.android.com/docs/security/bulletin/2017-03-01
- https://cve.imfht.com/detail/CVE-2017-0520
- https://www.cnvd.org.cn/flaw/show/CNVD-2017-31664
---

# Android Qualcomm crypto驱动程序远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/JbcuIpsESS5nAbW6gWrMZLb0bn1Yj-8uXYPPyYAJpIX0Inn2wWnK-pkgztPh6pHfW-nKmkvJHfvhCZxdvQJdr6NJJ5IyqCazNDTnTkbVZlPsoow90nc) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：Qualcomm crypto驱动程序
- **收录日期**：2016-11-26
- **PoC 状态**：Not yet public

## 描述

Android on Nexus 5X等是美国谷歌（Google）公司和开放手持设备联盟（简称OHA）共同开发的一套运行于Nexus 5X等（智能设备）中并以Linux为基础的开源操作系统。Qualcomm crypto driver是其中的一个Qualcomm加密驱动程序。 Android中的Qualcomm crypto驱动程序中存在远程代码执行漏洞。攻击者可利用该漏洞在内核上下文中执行任意代码，也可能造成拒绝服务。以下产品受到影响：Nexus 5X，6，6P,Android One，Pixel，Pixel XL。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2016-6725
- https://github.com/advisories/GHSA-334h-3w5w-cxp2
- https://www.cnvd.org.cn/flaw/show/CNVD-2017-01499
- https://cve.imfht.com/detail/CVE-2017-11056
- https://nvd.nist.gov/vuln/detail/CVE-2016-10230
- https://source.android.com/docs/security/bulletin/2017-03-01
- https://cve.imfht.com/detail/CVE-2017-0520
- https://www.cnvd.org.cn/flaw/show/CNVD-2017-31664
