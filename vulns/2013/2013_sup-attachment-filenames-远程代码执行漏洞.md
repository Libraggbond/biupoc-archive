---
title: Sup Attachment Filenames 远程代码执行漏洞
cve: ''
severity: 中危
type: 远程代码执行
vendor: ''
product: Sup Attachment Filenames
published: '2013-12-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/cGSEU9f54OImZzms42IZrwxoBnfKnHbxcMXS2qNWehK3SeBomaS3l8mIOiC05yV3s-ggWTMlmCEzhl8LimBEGNIkD4Be7UNS2JdZmg
references:
- https://nvd.nist.gov/vuln/detail/CVE-2013-4478
- https://www.miggo.io/vulnerability-database/cve/CVE-2013-4478
- https://www.cve.org/CVERecord?id=CVE-2013-4478
- https://github.com/advisories/GHSA-5f2p-6vjv-2q2m
- https://bugzilla.redhat.com/show_bug.cgi?id=CVE-2013-4478
- https://bugs.debian.org/cgi-bin/bugreport.cgi?bug=728232
- https://lwn.net/Articles/575309/
---

# Sup Attachment Filenames 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/cGSEU9f54OImZzms42IZrwxoBnfKnHbxcMXS2qNWehK3SeBomaS3l8mIOiC05yV3s-ggWTMlmCEzhl8LimBEGNIkD4Be7UNS2JdZmg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：远程代码执行
- **影响产品**：Sup Attachment Filenames
- **收录日期**：2013-12-08
- **PoC 状态**：Not yet public

## 描述

Sup是一款基于控制台的电子邮件客户端。 Sup 0.13.2.1之前的版本和0.14.1.1之前的0.14.x版本中存在安全漏洞。远程攻击者可通过电子邮件附件的文件名中的shell元字符利用该漏洞执行任意命令。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2013-4478
- https://www.miggo.io/vulnerability-database/cve/CVE-2013-4478
- https://www.cve.org/CVERecord?id=CVE-2013-4478
- https://github.com/advisories/GHSA-5f2p-6vjv-2q2m
- https://bugzilla.redhat.com/show_bug.cgi?id=CVE-2013-4478
- https://bugs.debian.org/cgi-bin/bugreport.cgi?bug=728232
- https://lwn.net/Articles/575309/
