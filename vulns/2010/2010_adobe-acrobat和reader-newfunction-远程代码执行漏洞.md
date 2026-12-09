---
title: Adobe Acrobat和Reader 'newfunction'远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: adobe
product: Reader
published: '2010-07-01'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/wbt-Ixb8kqVR91O46FmMxedUq-KUS_SucL-ufq6hP98PkJczoOgNSNfOcxbWmqhAPtYMq28TLWsOPdCjItQykp4eU_7XE9u6Xd8sFzU9Z5nWf077B-Vf
references:
- https://www.exploit-db.com/exploits/15086
- http://www.fortinet.com/ids/VID23305
- https://www.kb.cert.org/vuls/id/486225
- https://cve.imfht.com/detail/CVE-2010-2168?lang=en
- https://www.juniper.net/us/en/threatlabs/ips-signatures/detail.HTTP:STC:ADOBE:SWF-NEWFUNC.html
---

# Adobe Acrobat和Reader 'newfunction'远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/wbt-Ixb8kqVR91O46FmMxedUq-KUS_SucL-ufq6hP98PkJczoOgNSNfOcxbWmqhAPtYMq28TLWsOPdCjItQykp4eU_7XE9u6Xd8sFzU9Z5nWf077B-Vf) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：Reader
- **收录日期**：2010-07-01
- **PoC 状态**：Not yet public

## 描述

Adobe Reader和Acrobat都是美国奥多比（Adobe）公司的产品。Adobe Reader是一款免费的PDF文件阅读器，Acrobat是一款PDF文件编辑和转换工具。 基于Windows和Mac OS X的Adobe Reader和Acrobat 9.3.3之前的9.x版本，8.2.3之前的8.x版本中存在代码执行漏洞。远程攻击者可借助具有特制Flash内容的PDF文件执行任意代码，该Flash内容涉及newfunction (0x44)操作符和触发内存破坏的“无效指针漏洞”。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.exploit-db.com/exploits/15086
- http://www.fortinet.com/ids/VID23305
- https://www.kb.cert.org/vuls/id/486225
- https://cve.imfht.com/detail/CVE-2010-2168?lang=en
- https://www.juniper.net/us/en/threatlabs/ips-signatures/detail.HTTP:STC:ADOBE:SWF-NEWFUNC.html
