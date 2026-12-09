---
title: Fortinet FortiOS 远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: fortinet
product: Fortinet FortiOS
published: '2024-02-10'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/-VaxJTJbfPZXzEbHM3CDuSFJxRmTGvT74wGa-HkhN2J3jWm-G8W54QWJIqCfriuLShA5BqyuPt5aKwGJhqcecT8
references:
- https://www.hkcert.org/tc/security-bulletin/fortinet-products-remote-code-execution-vulnerabilities_20260114
- https://www.cnvd.org.cn/flaw/show/CNVD-2024-26328
- https://www.tenablecloud.cn/plugins/nessus/236788
- https://www.secrss.com/articles/55555
- https://www.51cto.com/article/834205.html
- https://avd.aliyun.com/detail?id=AVD-2024-21762
- https://fortiguard.fortinet.com/psirt/FG-IR-25-084
- https://arcticwolf.com/resources/blog/cve-2025-25249/
- https://www.esecurityplanet.com/threats/fortios-vulnerability-allows-remote-code-execution-without-login/
- https://www.hkcert.org/security-bulletin/fortinet-fortios-remote-code-execution-vulnerability_20250212
---

# Fortinet FortiOS 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/-VaxJTJbfPZXzEbHM3CDuSFJxRmTGvT74wGa-HkhN2J3jWm-G8W54QWJIqCfriuLShA5BqyuPt5aKwGJhqcecT8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：Fortinet FortiOS
- **收录日期**：2024-02-10
- **PoC 状态**：Not yet public

## 描述

Fortinet FortiOS是美国飞塔（Fortinet）公司的一套专用于FortiGate网络安全平台上的安全操作系统。该系统为用户提供防火墙、防病毒、IPSec/SSLVPN、Web内容过滤和反垃圾邮件等多种安全功能。 Fortinet FortiOS 存在一个越界写入漏洞，攻击者可以通过特制的请求执行未经授权的代码或命令。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.hkcert.org/tc/security-bulletin/fortinet-products-remote-code-execution-vulnerabilities_20260114
- https://www.cnvd.org.cn/flaw/show/CNVD-2024-26328
- https://www.tenablecloud.cn/plugins/nessus/236788
- https://www.secrss.com/articles/55555
- https://www.51cto.com/article/834205.html
- https://avd.aliyun.com/detail?id=AVD-2024-21762
- https://fortiguard.fortinet.com/psirt/FG-IR-25-084
- https://arcticwolf.com/resources/blog/cve-2025-25249/
- https://www.esecurityplanet.com/threats/fortios-vulnerability-allows-remote-code-execution-without-login/
- https://www.hkcert.org/security-bulletin/fortinet-fortios-remote-code-execution-vulnerability_20250212
