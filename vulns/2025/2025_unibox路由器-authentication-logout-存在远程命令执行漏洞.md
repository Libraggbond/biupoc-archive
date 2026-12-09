---
title: Unibox路由器 /authentication/logout 存在远程命令执行漏洞
cve: ''
severity: 高危
type: 命令注入
vendor: ''
product: Unibox
published: '2025-06-06'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/xO3hLUt-GXjwPca1O2Kg1u5kW-uPMMA-K5A7rfOvTcAMrCq1PyMMegDdV4_bX0JY4PRE9c5AeDWPzseIio6ap3kb_XTsmEUWi_BW7s1pWfSwJeZUrdgV1VaOSsAl7noH
references:
- https://ddpoc.com/DVB-2025-9284.html
- https://avd.aliyun.com/detail?id=AVD-2025-6102
- https://cve.imfht.com/detail/CVE-2025-6102
- https://mrxn.net/jswz/unibox-billing-logout-mac_address-rce.html
- https://ddpoc.com/DVB-2025-9117.html
- https://mrxn.net/jswz/unibox-authentication-test_userlogin-rce.html
---

# Unibox路由器 /authentication/logout 存在远程命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/xO3hLUt-GXjwPca1O2Kg1u5kW-uPMMA-K5A7rfOvTcAMrCq1PyMMegDdV4_bX0JY4PRE9c5AeDWPzseIio6ap3kb_XTsmEUWi_BW7s1pWfSwJeZUrdgV1VaOSsAl7noH) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：命令注入
- **影响产品**：Unibox
- **收录日期**：2025-06-06
- **PoC 状态**：Not yet public

## 描述

Unibox路由器 logout 存在远程命令执行漏洞。未授权的攻击者可通过该漏洞在服务器端任意执行代码，写入后门，获取服务器权限，进而控制整个路由器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://ddpoc.com/DVB-2025-9284.html
- https://avd.aliyun.com/detail?id=AVD-2025-6102
- https://cve.imfht.com/detail/CVE-2025-6102
- https://mrxn.net/jswz/unibox-billing-logout-mac_address-rce.html
- https://ddpoc.com/DVB-2025-9117.html
- https://mrxn.net/jswz/unibox-authentication-test_userlogin-rce.html
