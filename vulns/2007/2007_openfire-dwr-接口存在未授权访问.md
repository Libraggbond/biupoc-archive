---
title: Openfire DWR 接口存在未授权访问
cve: ''
severity: 中危
type: 未授权访问
vendor: igniterealtime
product: Openfire
published: '2007-06-01'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/KzcF90yWXeO3NBzg3W6ZkmpBXdC2i-uBPunWWjva-gw3serEMEoXjaOq7w3aCstimGAPHFtstQh6yfoiNRuI9t4t2w
references: []
---

# Openfire DWR 接口存在未授权访问

> 数据来源：[BiuPoC](https://poc.biu.life/ti/KzcF90yWXeO3NBzg3W6ZkmpBXdC2i-uBPunWWjva-gw3serEMEoXjaOq7w3aCstimGAPHFtstQh6yfoiNRuI9t4t2w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：Openfire
- **收录日期**：2007-06-01
- **PoC 状态**：Not yet public

## 描述

Openfire（前称Wildfire）是IgniteRealtime社区的一款采用Java开发且基于XMPP（前称Jabber，即时通讯协议）的跨平台开源实时协作（RTC）服务器，它能够构建高效率的即时通信服务器，并支持上万并发用户数量。 Openfire在实现存在漏洞，远程攻击者可以通过对Openfire的内嵌管理控制台(默认端口9999)向服务器上传恶意代码，导致以提升的权限执行任意指令。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
