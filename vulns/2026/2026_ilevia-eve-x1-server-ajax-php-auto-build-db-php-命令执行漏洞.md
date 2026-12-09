---
title: Ilevia EVE X1 Server /ajax/php/auto_build_db.php 命令执行漏洞
cve: ''
severity: 严重
type: 命令执行
vendor: ''
product: Ilevia EVE X1 Server
published: '2026-03-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/cuRWfQrQngzivnLyefkWjTY7YKaulBGpx6rOHbHoTKOX22krPJ6mCI1UQqth1TzESMHKEGOpP3rqTCAy5Tle8Kgv0F45TIG_UqWxC1D7i3wcL5bywN8zAMC6_Q
references:
- https://github.com/iSee857/ilevia-EVE-X1-Server
- https://www.vulncheck.com/advisories/ilevia-eve-x1-server-unauth-command-injection
- https://app.opencve.io/cve/?vendor=ilevia&product=eve_x1_server
- https://github.com/advisories/GHSA-hhp2-jq65-cjxx
- https://github.com/advisories/GHSA-5gcj-gcpw-q6q9
---

# Ilevia EVE X1 Server /ajax/php/auto_build_db.php 命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/cuRWfQrQngzivnLyefkWjTY7YKaulBGpx6rOHbHoTKOX22krPJ6mCI1UQqth1TzESMHKEGOpP3rqTCAy5Tle8Kgv0F45TIG_UqWxC1D7i3wcL5bywN8zAMC6_Q) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：命令执行
- **影响产品**：Ilevia EVE X1 Server
- **收录日期**：2026-03-09
- **PoC 状态**：Not yet public

## 描述

Ilevia EVE X1 Server 的 /ajax/php/auto_build_db.php 接口存在命令执行漏洞。请求参数在处理时未进行充分的校验与隔离，攻击者可在提交的参数中注入系统命令（如 nslookup poc...），从而在服务器上执行任意命令。该利用可通过 POST 请求远程触发。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/iSee857/ilevia-EVE-X1-Server
- https://www.vulncheck.com/advisories/ilevia-eve-x1-server-unauth-command-injection
- https://app.opencve.io/cve/?vendor=ilevia&product=eve_x1_server
- https://github.com/advisories/GHSA-hhp2-jq65-cjxx
- https://github.com/advisories/GHSA-5gcj-gcpw-q6q9
