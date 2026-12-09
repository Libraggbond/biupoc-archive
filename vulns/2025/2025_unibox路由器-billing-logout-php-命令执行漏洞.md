---
title: Unibox路由器 /billing/logout.php 命令执行漏洞
cve: ''
severity: 严重
type: 命令注入
vendor: ''
product: Unibox路由器
published: '2025-04-29'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/S-KGLRizU8KzD1Jze7Ye0662Rwtnz7ntYFuSFSmxNEr5TZTcvOxxcaO2HXWyb4VIpmfXe2fnv1NwwUE7HkcKwN2cxwC04OVTr7PiqhQyoMjW
references:
- https://mrxn.net/jswz/unibox-billing-logout-mac_address-rce.html
- https://ddpoc.com/DVB-2025-9117.html
- https://mrxn.net/record/202504
- https://github.com/Mr-xn/Penetration_Testing_POC
- https://mrxn.net/jswz/unibox-authentication-test_userlogin-rce.html
- https://mrxn.net/jswz/unibox-network-checkstatus_ping-rce.html
- https://vuldb.com/submit/590747
- https://cert.kenet.or.ke/cve-2025-6103-wifi-soft-unibox-controller-os-command-injection-vulnerability
- https://cve.imfht.com/detail/CVE-2025-6102?lang=en
---

# Unibox路由器 /billing/logout.php 命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/S-KGLRizU8KzD1Jze7Ye0662Rwtnz7ntYFuSFSmxNEr5TZTcvOxxcaO2HXWyb4VIpmfXe2fnv1NwwUE7HkcKwN2cxwC04OVTr7PiqhQyoMjW) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：命令注入
- **影响产品**：Unibox路由器
- **收录日期**：2025-04-29
- **PoC 状态**：Not yet public

## 描述

Wifi-soft UniBox controller 路由器产品中存在一个致命漏洞，/billing/logout.php受命令注入漏洞的影响。未授权的攻击者可通过该漏洞在服务器端任意执行代码，写入后门，获取服务器权限，进而控制整个路由器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/unibox-billing-logout-mac_address-rce.html
- https://ddpoc.com/DVB-2025-9117.html
- https://mrxn.net/record/202504
- https://github.com/Mr-xn/Penetration_Testing_POC
- https://mrxn.net/jswz/unibox-authentication-test_userlogin-rce.html
- https://mrxn.net/jswz/unibox-network-checkstatus_ping-rce.html
- https://vuldb.com/submit/590747
- https://cert.kenet.or.ke/cve-2025-6103-wifi-soft-unibox-controller-os-command-injection-vulnerability
- https://cve.imfht.com/detail/CVE-2025-6102?lang=en
