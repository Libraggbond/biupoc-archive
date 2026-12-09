---
title: Zeeways ZEEJOBSITE 'editresume_next.php'任意文件上传漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: ''
product: Zeeways ZEEJOBSITE
published: '2009-08-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/q7Vk7afe5-0D1NgFY3Sbt_2LEpx12evgbsaWi5_mMcyXqxdbWIEdfOrh0uzU2gYgXdIsg50dxJh8waM9wVnSCIqUWmqC4t8-1QOnqPrATVGOLD46tnNKVdpIUg
references:
- https://www.cve.org/CVERecord?id=CVE-2008-6913
- https://cxsecurity.com/cveshow/CVE-2008-6913
- https://www.incibe.es/en/incibe-cert/early-warning/vulnerabilities/cve-2008-6913
- https://www.threatquarters.com/cves/CVE-2008-6913
- https://cxsecurity.com/cveproduct/8422/13706/zeejobsite/
---

# Zeeways ZEEJOBSITE 'editresume_next.php'任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/q7Vk7afe5-0D1NgFY3Sbt_2LEpx12evgbsaWi5_mMcyXqxdbWIEdfOrh0uzU2gYgXdIsg50dxJh8waM9wVnSCIqUWmqC4t8-1QOnqPrATVGOLD46tnNKVdpIUg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：Zeeways ZEEJOBSITE
- **收录日期**：2009-08-08
- **PoC 状态**：Not yet public

## 描述

Zeeways ZEEJOBSITE 2.0中的editresume_next.php中的任意文件上传漏洞。远程攻击者通过上传一个具有可执行的扩展名的文件(例如，一个剖面图编辑操作中的图片文件)，然后再通过一个直接的对jobseekers/logos/的请求来访问该文件，以执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cve.org/CVERecord?id=CVE-2008-6913
- https://cxsecurity.com/cveshow/CVE-2008-6913
- https://www.incibe.es/en/incibe-cert/early-warning/vulnerabilities/cve-2008-6913
- https://www.threatquarters.com/cves/CVE-2008-6913
- https://cxsecurity.com/cveproduct/8422/13706/zeejobsite/
