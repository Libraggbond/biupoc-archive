---
title: Bastian Allgeier Kirby 任意文件上传漏洞
cve: ''
severity: 中危
type: 其他
vendor: ''
product: Bastian Allgeier Kirby
published: '2015-11-20'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/V2u4rbljqON3riNnELh2H3rtPGs5-0YFyyeVIVK0D4UWJBBNNK6R4jiQIqQ3891Ev2MxnNcFHbmIY-EpSWKYHk1GSdoURdfEafI
references:
- https://avd.aliyun.com/detail?id=AVD-2015-7773
- https://cve.imfht.com/detail/CVE-2015-7773
- https://cve.yack.one/products/bastian-allgeier:kirby
- https://strobes.co/vi/cve/CVE-2015-7773/
- https://www.threatquarters.com/cves/CVE-2015-7773
- https://legalhackers.com/advisories/KirbyCMS-CSRF-PHP-File-Upload-Vulnerability.html
- https://github.com/getkirby/kirby/security/advisories/GHSA-xrvh-rvc4-5m43
---

# Bastian Allgeier Kirby 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/V2u4rbljqON3riNnELh2H3rtPGs5-0YFyyeVIVK0D4UWJBBNNK6R4jiQIqQ3891Ev2MxnNcFHbmIY-EpSWKYHk1GSdoURdfEafI) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：其他
- **影响产品**：Bastian Allgeier Kirby
- **收录日期**：2015-11-20
- **PoC 状态**：Not yet public

## 描述

Bastian Allgeier Kirby是德国Bastian llgeiergs公司的一套内容管理系统（CMS）。 Bastian Allgeier Kirby 2.1.1及之前版本的Panel组件中存在任意文件上传漏洞。远程攻击者可通过上传非扩展文件并将该文件命名为扩展文件，利用该漏洞执行任意PHP代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://avd.aliyun.com/detail?id=AVD-2015-7773
- https://cve.imfht.com/detail/CVE-2015-7773
- https://cve.yack.one/products/bastian-allgeier:kirby
- https://strobes.co/vi/cve/CVE-2015-7773/
- https://www.threatquarters.com/cves/CVE-2015-7773
- https://legalhackers.com/advisories/KirbyCMS-CSRF-PHP-File-Upload-Vulnerability.html
- https://github.com/getkirby/kirby/security/advisories/GHSA-xrvh-rvc4-5m43
