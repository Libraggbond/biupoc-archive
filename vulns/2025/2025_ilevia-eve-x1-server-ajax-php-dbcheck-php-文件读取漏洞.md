---
title: Ilevia EVE X1 Server /ajax/php/dbcheck.php 文件读取漏洞
cve: ''
severity: 高危
type: 文件读取
vendor: ''
product: Ilevia EVE X1 Server
published: '2025-09-05'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/G0JS24OhhuVE5s9S-Spb77ki6spBQkpj4salQTBYGJiOWTir67OGxC4iYa6YaqroGr50qmaFjTzPcRios5h-cAN2FAsX3CfePrtYFR5WJAvbjadmpg
references:
- https://sploitus.com/exploit?id=ZSL-2025-5955
- https://zero.redgem.net/?p=31577
- https://www.vulncheck.com/advisories/ilevia-eve-x1-server-unauth-file-disclosure
- https://app.opencve.io/cve/?vendor=ilevia&product=eve_x1_server
- https://sploitus.com/exploit?id=PACKETSTORM:211412
- https://github.com/iSee857/ilevia-EVE-X1-Server
---

# Ilevia EVE X1 Server /ajax/php/dbcheck.php 文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/G0JS24OhhuVE5s9S-Spb77ki6spBQkpj4salQTBYGJiOWTir67OGxC4iYa6YaqroGr50qmaFjTzPcRios5h-cAN2FAsX3CfePrtYFR5WJAvbjadmpg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取
- **影响产品**：Ilevia EVE X1 Server
- **收录日期**：2025-09-05
- **PoC 状态**：Not yet public

## 描述

Ilevia EVE X1 Server是一个紧凑而多功能的智能建筑自动化解决方案，支持多种协议并提供广泛的定制选项。其 t/ajax/php/dbcheck.php接口存在文件读取漏洞，攻击者可以通过该漏洞读取系统中的敏感文件，导致信息泄露和潜在的安全风险。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://sploitus.com/exploit?id=ZSL-2025-5955
- https://zero.redgem.net/?p=31577
- https://www.vulncheck.com/advisories/ilevia-eve-x1-server-unauth-file-disclosure
- https://app.opencve.io/cve/?vendor=ilevia&product=eve_x1_server
- https://sploitus.com/exploit?id=PACKETSTORM:211412
- https://github.com/iSee857/ilevia-EVE-X1-Server
