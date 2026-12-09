---
title: Ignite Realtime Openfire 拒绝服务漏洞
cve: ''
severity: 高危
type: 未授权访问
vendor: igniterealtime
product: Ignite Realtime Openfire
published: '2014-04-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/4Xuc4k9tcCfvsJJLDAU9n7A5-ESqjL7Ugmq03Tq-8267__vR8JZR30mpy_DD8YkcoKjY2Zxa_qQJTMKTw-UDlZgme_I
references: []
---

# Ignite Realtime Openfire 拒绝服务漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/4Xuc4k9tcCfvsJJLDAU9n7A5-ESqjL7Ugmq03Tq-8267__vR8JZR30mpy_DD8YkcoKjY2Zxa_qQJTMKTw-UDlZgme_I) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：Ignite Realtime Openfire
- **收录日期**：2014-04-11
- **PoC 状态**：Not yet public

## 描述

Ignite Realtime Openfire（前称Wildfire）是IgniteRealtime社区的一款采用Java开发且基于XMPP（前称Jabber，即时通讯协议）的跨平台开源实时协作（RTC）服务器，它能够构建高效率的即时通信服务器，并支持上万并发用户数量。 Ignite Realtime Openfire 3.9.1及之前的版本中存在安全漏洞，该漏洞源于程序没有正确限制对压缩的XML元素的处理。远程攻击者可借助特制的XMPP流利用该漏洞造成拒绝服务（资源消耗）。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
