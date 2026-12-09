---
title: Openfire /db-access.jsp 路径存在跨站脚本漏洞
cve: ''
severity: 低危
type: XSS
vendor: igniterealtime
product: Openfire
published: '2020-12-13'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/r6oCAe73Z7uFvfmmnWSTSkDAGDK7qkvGVj1NylCwKeeOH3K0cgRql6GqRNQLuD_r3aw-gwW7e5kU61PcQ_QKfsYdwegW6rNNRqPAwtD7Hket
references: []
---

# Openfire /db-access.jsp 路径存在跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/r6oCAe73Z7uFvfmmnWSTSkDAGDK7qkvGVj1NylCwKeeOH3K0cgRql6GqRNQLuD_r3aw-gwW7e5kU61PcQ_QKfsYdwegW6rNNRqPAwtD7Hket) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **漏洞类型**：XSS
- **影响产品**：Openfire
- **收录日期**：2020-12-13
- **PoC 状态**：Not yet public

## 描述

Ignite Realtime Openfire是Ignite Realtime社区的一款采用Java开发且基于XMPP（前称Jabber，即时通讯协议）的跨平台开源实时协作（RTC）服务器，它能够构建高效率的即时通信服务器，并支持上万并发用户数量。 Ignite Realtime Openfire 4.6.0 存在跨站脚本漏洞，该漏洞源于plugins/dbaccess/db-access.jsp存储XSS。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
