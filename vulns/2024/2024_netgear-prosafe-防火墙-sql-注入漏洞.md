---
title: Netgear ProSafe 防火墙 SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入
vendor: netgear
product: Netgear ProSafe
published: '2024-07-10'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/4uzU0NtpEd8AO-ZkIKC5jLMPnsDkPug7OYEk8e7IcesgUs-bYP5cle-rVkXGdD9kB1YlqVs38E8IYLPrOhZGkQX5yd1q
references:
- https://gobysec.net/updates#Netgear
---

# Netgear ProSafe 防火墙 SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/4uzU0NtpEd8AO-ZkIKC5jLMPnsDkPug7OYEk8e7IcesgUs-bYP5cle-rVkXGdD9kB1YlqVs38E8IYLPrOhZGkQX5yd1q) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入
- **影响产品**：Netgear ProSafe
- **收录日期**：2024-07-10
- **PoC 状态**：Not yet public

## 描述

Netgear ProSafe 防火墙是美国网件公司旗下一款 ProSafe 无线路由 VPN 防火墙。Netgear ProSafe 防火墙固件版本 4.3.5-3 及之前存在SQL注入漏洞。攻击者除了可以利用 SQL 注入漏洞获取数据库中的信息（例如，管理员后台密码、站点的用户个人信息）之外，甚至在高权限的情况可向服务器中写入木马，进一步获取服务器系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#Netgear
