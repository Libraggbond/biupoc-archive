---
title: Openfire /setup-host-settings.jsp 路径存在跨站脚本漏洞
cve: ''
severity: 低危
type: XSS
vendor: igniterealtime
product: Openfire
published: '2017-10-27'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/X6qVLSDu7Kjip27bRPWkQni1lHJpFyGlnYByq_K-dSbQjRgrYf_JoLiapE9l5Q_TU-hM61IiRk-5ZuN3-7i51Zayh-Q39jnIe0yOE6Gl7QooLq8m4eU50CFs8w
references: []
---

# Openfire /setup-host-settings.jsp 路径存在跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/X6qVLSDu7Kjip27bRPWkQni1lHJpFyGlnYByq_K-dSbQjRgrYf_JoLiapE9l5Q_TU-hM61IiRk-5ZuN3-7i51Zayh-Q39jnIe0yOE6Gl7QooLq8m4eU50CFs8w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **漏洞类型**：XSS
- **影响产品**：Openfire
- **收录日期**：2017-10-27
- **PoC 状态**：Not yet public

## 描述

Ignite Realtime Openfire Server（前称Wildfire）是IgniteRealtime社区的一款采用Java开发且基于XMPP（前称Jabber，即时通讯协议）的跨平台开源实时协作（RTC）服务器，它能够构建高效率的即时通信服务器，并支持上万并发用户数量。 Ignite Realtime Openfire Server 4.1.7之前的版本中的Admin Console存在跨站脚本漏洞。远程攻击者可借助特制的setup/setup-host-settings.jsp?domain=链接利用该漏洞执行任意客户端JavaScript代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
