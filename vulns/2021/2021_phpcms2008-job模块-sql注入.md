---
title: phpcms2008 job模块-SQL注入
cve: ''
severity: 高危
type: SQL注入
vendor: php
product: PHP
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/zrVz5nVCCRiI69RFODIq59EKeap7hHZBEUgTtKBYpwKpxdnm9BvYoz3-o8B0zVBiSZ_FhjkvOQ
references:
- https://www.ddpoc.com/DVB-2021-1328.html
---

# phpcms2008 job模块-SQL注入

> 数据来源：[BiuPoC](https://poc.biu.life/ti/zrVz5nVCCRiI69RFODIq59EKeap7hHZBEUgTtKBYpwKpxdnm9BvYoz3-o8B0zVBiSZ_FhjkvOQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：PHP
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】phpcms 【漏洞描述】 该漏洞存在于/yp/job.php这个文件中,$genre =urldecode($genre);用urldecode做了解码导致绕过魔术转义，从而产生了sql注入漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-1328.html
