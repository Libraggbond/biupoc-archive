---
title: Ignite Realtime Openfire 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: igniterealtime
product: Ignite Realtime Openfire
published: '2018-06-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/_KSX4psaDq06cWKv8Kc2jILueo2JjQ4IGGEup2jBXBNMPkRlDdVsTKt9JOOjrgLpK1vPm_lGHtxs6eRgI1KW9CZJaSpwtA
references: []
---

# Ignite Realtime Openfire 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/_KSX4psaDq06cWKv8Kc2jILueo2JjQ4IGGEup2jBXBNMPkRlDdVsTKt9JOOjrgLpK1vPm_lGHtxs6eRgI1KW9CZJaSpwtA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：Ignite Realtime Openfire
- **收录日期**：2018-06-14
- **PoC 状态**：Not yet public

## 描述

Ignite Realtime Openfire是Ignite Realtime社区的一款采用Java开发且基于XMPP（前称Jabber，即时通讯协议）的跨平台开源实时协作（RTC）服务器，它能够构建高效率的即时通信服务器，并支持上万并发用户数量。 Ignite Realtime Openfire 3.9.2之前版本中存在跨站脚本漏洞，该漏洞源于程序没有正确的验证用户提交的输入。远程攻击者借助特制的URL利用该漏洞在用户的Web浏览器中执行脚本，窃取基于cookie的用户身份验证凭证。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
