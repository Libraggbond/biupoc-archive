---
title: Sharetronix 任意文件上传漏洞
cve: ''
severity: 中危
type: 其他
vendor: ''
product: Sharetronix
published: '2014-06-13'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/6RfdtFFFPMD9A8_WIglcdIHXlXZJe0LdCuAK5Klw4Crsz7qAmIgckJBwzAKC4dCjcNMLByCE0JUeW49AV-as
references:
- https://nvd.nist.gov/vuln/detail/CVE-2013-5353
- https://avd.aliyun.com/detail?id=AVD-2013-5353
- https://karmainsecurity.com/research
- https://www.threatquarters.com/cves/CVE-2013-5353
- https://secunia.com/secunia_research/2013-9/
---

# Sharetronix 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/6RfdtFFFPMD9A8_WIglcdIHXlXZJe0LdCuAK5Klw4Crsz7qAmIgckJBwzAKC4dCjcNMLByCE0JUeW49AV-as) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：其他
- **影响产品**：Sharetronix
- **收录日期**：2014-06-13
- **PoC 状态**：Not yet public

## 描述

Sharetronix是美国Sharetronix公司的一套开源的可以发布视频、音乐、文件和文字的多媒体微博客平台。 Sharetronix 3.1.1.3版本和3.1.1及之前版本的system/controllers/ajax/attachments.php脚本存在任意文件上传漏洞。远程攻击者可通过上传可执行的扩展文件利用该漏洞执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2013-5353
- https://avd.aliyun.com/detail?id=AVD-2013-5353
- https://karmainsecurity.com/research
- https://www.threatquarters.com/cves/CVE-2013-5353
- https://secunia.com/secunia_research/2013-9/
