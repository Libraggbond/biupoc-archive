---
title: Adobe Acrobat和Reader 'pushstring' 和'debugfile'远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: adobe
product: Reader
published: '2010-07-01'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/W6rDr2T53rQB0xRIy0uP9T3q9gjD_utKBKWzPGW8Ihkh_rWTIYrO3IgJlEFcroopm2gOEkgiw_X6o2DklWM_6uGLOy7tFJxAOf47dNAPMTNetglbH4v6aDgRJkqUEg5cb-22
references:
- https://nvd.nist.gov/vuln/detail/CVE-2010-2201
- https://cve.org/CVERecord?id=CVE-2010-2201
- https://github.com/0xCyberY/CVE-T4PDF
- https://ubuntu.com/security/CVE-2010-2201
- https://www.cve.org/CVERecord?id=CVE-2010-2201
- https://blog.talosintelligence.com/vuln-spotlight-adobe-rce-may-2019/
- https://helpx.adobe.com/security/products/acrobat/apsb26-43.html
---

# Adobe Acrobat和Reader 'pushstring' 和'debugfile'远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/W6rDr2T53rQB0xRIy0uP9T3q9gjD_utKBKWzPGW8Ihkh_rWTIYrO3IgJlEFcroopm2gOEkgiw_X6o2DklWM_6uGLOy7tFJxAOf47dNAPMTNetglbH4v6aDgRJkqUEg5cb-22) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：Reader
- **收录日期**：2010-07-01
- **PoC 状态**：Not yet public

## 描述

Adobe Reader和Acrobat都是美国奥多比（Adobe）公司的产品。Adobe Reader是一款免费的PDF文件阅读器，Acrobat是一款PDF文件编辑和转换工具。 Adobe Reader和Acrobat 9.3.3之前的9.x版本，以及基于Windows和Mac OS X的8.2.3之前的8.x版本中存在代码执行漏洞。远程攻击者可借助带有特制Flash内容的PDF文件执行任意代码，该Flash内容涉及pushstring (0x2C)运算符，debugfile (0xF1)运算符，以及触发内存破坏的“无效指针漏洞”。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2010-2201
- https://cve.org/CVERecord?id=CVE-2010-2201
- https://github.com/0xCyberY/CVE-T4PDF
- https://ubuntu.com/security/CVE-2010-2201
- https://www.cve.org/CVERecord?id=CVE-2010-2201
- https://blog.talosintelligence.com/vuln-spotlight-adobe-rce-may-2019/
- https://helpx.adobe.com/security/products/acrobat/apsb26-43.html
