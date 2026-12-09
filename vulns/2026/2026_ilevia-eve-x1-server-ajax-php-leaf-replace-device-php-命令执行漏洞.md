---
title: Ilevia EVE X1 Server /ajax/php/leaf_replace_device.php 命令执行漏洞
cve: ''
severity: 严重
type: 命令执行
vendor: ''
product: Ilevia EVE X1 Server
published: '2026-01-05'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/NWhn-M0sfPbe-HYKSVnRGDPzr0bCFDLqLeoR610Zx9opo2pnbosXz2EPzNHkXb8MBtAneDfjY82P7lNXjAB2X6gPND2IpDIXYUcQFaFTZXotD2PptAkTQ_6-IrGWRklG
references:
- https://github.com/iSee857/ilevia-EVE-X1-Server
- https://www.vulncheck.com/advisories/ilevia-eve-x1-server-unauth-command-injection
- https://github.com/advisories/GHSA-5gcj-gcpw-q6q9
- https://app.opencve.io/cve/?vendor=ilevia&product=eve_x1_server
- https://github.com/advisories/GHSA-hhp2-jq65-cjxx
- https://www.vulncheck.com/advisories/ilevia-eve-x1-server-absolute-path-traversal
- https://github.com/advisories/GHSA-vrhc-cgwx-m2qw
---

# Ilevia EVE X1 Server /ajax/php/leaf_replace_device.php 命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/NWhn-M0sfPbe-HYKSVnRGDPzr0bCFDLqLeoR610Zx9opo2pnbosXz2EPzNHkXb8MBtAneDfjY82P7lNXjAB2X6gPND2IpDIXYUcQFaFTZXotD2PptAkTQ_6-IrGWRklG) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：命令执行
- **影响产品**：Ilevia EVE X1 Server
- **收录日期**：2026-01-05
- **PoC 状态**：Not yet public

## 描述

Ilevia EVE X1 Server 系统中，/ajax/php/leaf_replace_device.php 接口存在命令执行漏洞，该接口在处理用户提供的参数时缺乏有效的安全校验，攻击者可构造恶意请求触发服务器执行任意系统命令，从而实现远程命令执行。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/iSee857/ilevia-EVE-X1-Server
- https://www.vulncheck.com/advisories/ilevia-eve-x1-server-unauth-command-injection
- https://github.com/advisories/GHSA-5gcj-gcpw-q6q9
- https://app.opencve.io/cve/?vendor=ilevia&product=eve_x1_server
- https://github.com/advisories/GHSA-hhp2-jq65-cjxx
- https://www.vulncheck.com/advisories/ilevia-eve-x1-server-absolute-path-traversal
- https://github.com/advisories/GHSA-vrhc-cgwx-m2qw
