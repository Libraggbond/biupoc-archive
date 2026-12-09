---
title: Ilevia EVE X1 Server /ajax/history/get_history_data_odic.php 命令执行漏洞
cve: ''
severity: 严重
type: 命令执行
vendor: ''
product: Ilevia EVE X1 Server
published: '2026-01-05'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/4gKhRpL6OaMfmP9yUu-WrOQ1iZ8Sl5Jr3rZQbN8R4Fjz1oCx553ebI4EuVaQ_2kQJRkb2BfEbjcsllBpiMX4KNztSOGaGcARKIoWkHK4_bwUEvku4M8iKuVrP477nlVNBd0K
references:
- https://github.com/iSee857/ilevia-EVE-X1-Server
- https://fortiguard.fortinet.com/encyclopedia/ips/58761
- https://app.opencve.io/cve/?vendor=ilevia&product=eve_x1_server
- https://www.isssource.com/ilevia-fixes-eve-x1-server/
- https://www.vulncheck.com/advisories/ilevia-eve-x1-server-unauth-command-injection
- https://vulmon.com/vulnerabilitydetails?qid=CVE-2025-60738
- https://www.vulncheck.com/advisories/ilevia-eve-x1-server-auth-command-injection
- https://github.com/advisories/GHSA-5gcj-gcpw-q6q9
- https://cve.imfht.com/product/EVE%20X1%20Server?lang=en
---

# Ilevia EVE X1 Server /ajax/history/get_history_data_odic.php 命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/4gKhRpL6OaMfmP9yUu-WrOQ1iZ8Sl5Jr3rZQbN8R4Fjz1oCx553ebI4EuVaQ_2kQJRkb2BfEbjcsllBpiMX4KNztSOGaGcARKIoWkHK4_bwUEvku4M8iKuVrP477nlVNBd0K) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：命令执行
- **影响产品**：Ilevia EVE X1 Server
- **收录日期**：2026-01-05
- **PoC 状态**：Not yet public

## 描述

Ilevia EVE X1 Server 系统中，/ajax/history/get_history_data_odic.php 接口存在命令执行漏洞，该接口在处理用户提交的参数时缺乏有效的安全校验，攻击者可构造恶意请求触发服务器执行任意系统命令。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/iSee857/ilevia-EVE-X1-Server
- https://fortiguard.fortinet.com/encyclopedia/ips/58761
- https://app.opencve.io/cve/?vendor=ilevia&product=eve_x1_server
- https://www.isssource.com/ilevia-fixes-eve-x1-server/
- https://www.vulncheck.com/advisories/ilevia-eve-x1-server-unauth-command-injection
- https://vulmon.com/vulnerabilitydetails?qid=CVE-2025-60738
- https://www.vulncheck.com/advisories/ilevia-eve-x1-server-auth-command-injection
- https://github.com/advisories/GHSA-5gcj-gcpw-q6q9
- https://cve.imfht.com/product/EVE%20X1%20Server?lang=en
