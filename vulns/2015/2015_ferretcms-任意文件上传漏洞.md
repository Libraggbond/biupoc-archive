---
title: FerretCMS 任意文件上传漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: ''
product: FerretCMS
published: '2015-01-28'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/p7fnLdmF3CQ9uC3UMaiwyvq9jPdrFOMllbUncWN5rEbdUA8w08HCbzLUNJo7eY4PHi8X6yCfJtPgRFX21g
references:
- https://www.cnvd.org.cn/flaw/show/CNVD-2015-00746
- https://cve.imfht.com/detail/CVE-2015-1371
- https://www.cvedetails.com/cve/CVE-2015-1371/
- https://www.nsfocus.net/vulndb/29157
- https://seclists.org/fulldisclosure/2015/Jan/98
- https://www.openwall.com/lists/oss-security/2015/01/23/3
- https://github.com/JRogaishio/SimpleCMS/issues/63
---

# FerretCMS 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/p7fnLdmF3CQ9uC3UMaiwyvq9jPdrFOMllbUncWN5rEbdUA8w08HCbzLUNJo7eY4PHi8X6yCfJtPgRFX21g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：FerretCMS
- **收录日期**：2015-01-28
- **PoC 状态**：Not yet public

## 描述

FerretCMS是一套基于PHP和MySQL的内容管理系统（CMS）。该系统提供页面管理、模板管理和用户管理等功能。 FerretCMS 1.0.4-alpha版本中存在任意文件上传漏洞。远程攻击者可通过上传可执行文件，并发送直接的请求访问该文件利用该漏洞执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cnvd.org.cn/flaw/show/CNVD-2015-00746
- https://cve.imfht.com/detail/CVE-2015-1371
- https://www.cvedetails.com/cve/CVE-2015-1371/
- https://www.nsfocus.net/vulndb/29157
- https://seclists.org/fulldisclosure/2015/Jan/98
- https://www.openwall.com/lists/oss-security/2015/01/23/3
- https://github.com/JRogaishio/SimpleCMS/issues/63
