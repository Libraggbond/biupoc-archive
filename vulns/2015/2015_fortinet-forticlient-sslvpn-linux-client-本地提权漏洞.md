---
title: Fortinet FortiClient SSLVPN Linux Client 本地提权漏洞
cve: ''
severity: 低危
type: 未授权访问
vendor: fortinet
product: ssl
published: '2015-07-29'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/_7hBQTrke-niZj2aV8XdIf0NmGVUkhU2owTBL1tOhW6tlLayoFvoZBynKtOUv4GDIUnf1k5JbIP3Sg6XBrk86N3WU7cwXcW3jgeNtYk
references:
- https://stack.chaitin.com/vuldb/detail/7882a30d-9de6-4511-a742-c553947e4182
---

# Fortinet FortiClient SSLVPN Linux Client 本地提权漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/_7hBQTrke-niZj2aV8XdIf0NmGVUkhU2owTBL1tOhW6tlLayoFvoZBynKtOUv4GDIUnf1k5JbIP3Sg6XBrk86N3WU7cwXcW3jgeNtYk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **漏洞类型**：未授权访问
- **影响产品**：ssl
- **收录日期**：2015-07-29
- **PoC 状态**：Not yet public

## 描述

Fortinet FortiClient是美国飞塔（Fortinet）公司的一套为终端提供安全的软件解决方案，它提供IPsec和SSL 加密、广域网优化、终端合规和双因子认证等功能。FortiClient SSLVPN Linux client是SSL VPN（虚拟专用网）产品的Linux客户端软件。 Fortinet FortiClient SSLVPN Linux客户端存在本地提权漏洞。攻击者可利用该漏洞以本地访问权限执行符号链接攻击，在受影响应用程序上下文中覆盖任意文件，也有可能删除或损坏敏感文件，造成权限提升或拒绝服务。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/7882a30d-9de6-4511-a742-c553947e4182
