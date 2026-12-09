---
title: Bits Video Script 任意文件上传漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: ''
product: Bits Video Script
published: '2010-01-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/wb18I0RQmxPOKrsV8_h9fMXoOWOAhFhLgXEDbTlOn1eWEz7GFwkPLjnfx2lg94Fw-WmIXRskxJ2J-dPEg8dvSxpHZMR5
references:
- https://www.exploit-db.com/exploits/34119
- https://www.vulmon.com/searchpage?sortby=byrelevance&q=arbitrary&page=2
- https://neosense.com/exploits?q=author%3AUSH&page=14
- https://neosense.com/exploits?page=1604
---

# Bits Video Script 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/wb18I0RQmxPOKrsV8_h9fMXoOWOAhFhLgXEDbTlOn1eWEz7GFwkPLjnfx2lg94Fw-WmIXRskxJ2J-dPEg8dvSxpHZMR5) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：Bits Video Script
- **收录日期**：2010-01-22
- **PoC 状态**：Not yet public

## 描述

BitScripts Bits Video Script 2.04和2.05 Gold Beta版本中的register.php和addvideo.php存在多个自由文件上载漏洞。程攻击者可以借助对未明目录中文件的一个直接请求，用一个执行扩展名上载文件并执行任意代码，并访问该文件。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.exploit-db.com/exploits/34119
- https://www.vulmon.com/searchpage?sortby=byrelevance&q=arbitrary&page=2
- https://neosense.com/exploits?q=author%3AUSH&page=14
- https://neosense.com/exploits?page=1604
