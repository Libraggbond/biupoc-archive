---
title: Ignite Realtime Openfire 多个跨站请求伪造漏洞
cve: ''
severity: 高危
type: CSRF
vendor: igniterealtime
product: Ignite Realtime Openfire
published: '2015-09-17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/HI3ZXAsUGUKrMjcQq_mUJp3jOQguxd_vFA35XPrLXo8xni6k_XfCQE68qFbKgBX7tjxsnKMVeE6eQDoJwx_kDpfbBJb8StcO4kRpa8C2VyBQtA
references: []
---

# Ignite Realtime Openfire 多个跨站请求伪造漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/HI3ZXAsUGUKrMjcQq_mUJp3jOQguxd_vFA35XPrLXo8xni6k_XfCQE68qFbKgBX7tjxsnKMVeE6eQDoJwx_kDpfbBJb8StcO4kRpa8C2VyBQtA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：CSRF
- **影响产品**：Ignite Realtime Openfire
- **收录日期**：2015-09-17
- **PoC 状态**：Not yet public

## 描述

Ignite Realtime Openfire（前称Wildfire）是IgniteRealtime社区的一款采用Java开发且基于XMPP（前称Jabber，即时通讯协议）的跨平台开源实时协作（RTC）服务器，它能够构建高效率的即时通信服务器，并支持上万并发用户数量。 Ignite Realtime Openfire 3.10.2版本中存在多个跨站请求伪造漏洞。远程攻击者可通过向user-password.jsp脚本发送特制的请求利用该漏洞更改密码；通过向user-create.jsp脚本发送特制的请求利用该漏洞添加用户；通过向server-props.jsp脚本发送特制的请求利用该漏洞禁用服务器上的SSL；通过向plugins/clientcontrol/permitted-clients.jsp脚本发送特制的请求利用该漏洞添加客户端。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
