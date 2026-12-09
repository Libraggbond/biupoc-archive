---
title: Google SketchUp \'.SKP\'文件无效Edge Geometry远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: ''
product: Google SketchUp
published: '2012-04-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/gH523Gos_NvWwW5-UYefRYt2VYtu-Q0rK31cCryNVKZl8A_K_yZR-dFSQ994PHLR3kwEcyVG2Ably7zGFlIHiTsWmuA21I0z0Mc6a1Nwz8cT-2S_GOnRsH3phwccexJc8yX-YA
references:
- https://nvd.nist.gov/vuln/detail/CVE-2011-2478
- https://cve.imfht.com/detail/CVE-2011-2478
- https://learn.microsoft.com/en-us/security-updates/vulnerabilityresearchadvisories/2011/msvr11-006
- https://www.tenable.com/plugins/nessus/56980
- https://www.nsfocus.net/vulndb/17070
- https://www.hkcert.org/security-bulletin/google-sketchup-skp-file-processing-vulnerability
- https://cxsecurity.com/cveproduct/1351/19951/sketchup/
- https://avd.aliyun.com/detail?id=AVD-2024-7510
---

# Google SketchUp \'.SKP\'文件无效Edge Geometry远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/gH523Gos_NvWwW5-UYefRYt2VYtu-Q0rK31cCryNVKZl8A_K_yZR-dFSQ994PHLR3kwEcyVG2Ably7zGFlIHiTsWmuA21I0z0Mc6a1Nwz8cT-2S_GOnRsH3phwccexJc8yX-YA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：Google SketchUp
- **收录日期**：2012-04-18
- **PoC 状态**：Not yet public

## 描述

Google Sketchup是用于创建3D模型的工具。Google SketchUp 8之前版本中存在远程代码执行漏洞。此漏洞源于SketchUp解析特制的.SKP文件的方式中，攻击者可利用此漏洞造成SketchUp意外崩溃并执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2011-2478
- https://cve.imfht.com/detail/CVE-2011-2478
- https://learn.microsoft.com/en-us/security-updates/vulnerabilityresearchadvisories/2011/msvr11-006
- https://www.tenable.com/plugins/nessus/56980
- https://www.nsfocus.net/vulndb/17070
- https://www.hkcert.org/security-bulletin/google-sketchup-skp-file-processing-vulnerability
- https://cxsecurity.com/cveproduct/1351/19951/sketchup/
- https://avd.aliyun.com/detail?id=AVD-2024-7510
