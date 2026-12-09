---
title: PHP-Nuke DownloadsPlus模块任意文件上传漏洞
cve: ''
severity: 中危
type: 其他
vendor: php
product: PHP
published: '2008-10-28'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/-7BTC-358mlaKlqovj84JREmhVhGkKQ04ncdXlWs5Qnxs6_0qV8Yp7BA6YJiUqxmXGJhHNyFp9IHKjttf9MrrzGcx6EaOkXJ8MoHJIOppQ
references:
- https://www.exploit-db.com/exploits/31702
- https://www.cve.org/CVERecord?id=CVE-2008-4767
- https://nvd.nist.gov/vuln/detail/CVE-2008-4767
- https://www.securityfocus.com/bid/28919/info
- https://www.exploit-db.com/exploits/35854
- https://www.exploit-db.com/exploits/35853
---

# PHP-Nuke DownloadsPlus模块任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/-7BTC-358mlaKlqovj84JREmhVhGkKQ04ncdXlWs5Qnxs6_0qV8Yp7BA6YJiUqxmXGJhHNyFp9IHKjttf9MrrzGcx6EaOkXJ8MoHJIOppQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：其他
- **影响产品**：PHP
- **收录日期**：2008-10-28
- **PoC 状态**：Not yet public

## 描述

PHP-Nuke中的DownloadsPlus模块存在任意文件上传漏洞。远程攻击者可以通过先上传一个带有(1).htm、(2).html、或(3).txt扩展名的文件，然后再借助一个对该文件的直接请求来访问它从而实现任意代码执行。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.exploit-db.com/exploits/31702
- https://www.cve.org/CVERecord?id=CVE-2008-4767
- https://nvd.nist.gov/vuln/detail/CVE-2008-4767
- https://www.securityfocus.com/bid/28919/info
- https://www.exploit-db.com/exploits/35854
- https://www.exploit-db.com/exploits/35853
