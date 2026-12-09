---
title: Cisco IOS XE Web UI 存在权限提升漏洞
cve: ''
severity: 高危
type: 认证绕过/未认证
vendor: cisco
product: Cisco IOS
published: '2024-05-01'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/_T2bKlE4YMk102_HKpnMGGqhos7QWgVgpEgJLGBCOmvC1QzZUgxqbsj6c37OcQzvxJb0oxobb5hXszOX8F8cwPuc9M_gw4c
references:
- https://www.ddpoc.com/DVB-2024-6999.html
---

# Cisco IOS XE Web UI 存在权限提升漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/_T2bKlE4YMk102_HKpnMGGqhos7QWgVgpEgJLGBCOmvC1QzZUgxqbsj6c37OcQzvxJb0oxobb5hXszOX8F8cwPuc9M_gw4c) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：认证绕过/未认证
- **影响产品**：Cisco IOS
- **收录日期**：2024-05-01
- **PoC 状态**：Not yet public

## 描述

当Cisco IOS XE 软件的webUI暴露于互联网或不受信任的网络时，未经身份验证的远程攻击者可以利用该漏洞在受影响的系统上创建具有15级访问权限的帐户。攻击者可以利用该帐户来控制受影响的系统。利用条件：需要启用HTTP Server或者HTTPS Server。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2024-6999.html
