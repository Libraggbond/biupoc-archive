---
title: Igniterealtime Openfire jabber:iq:auth "passwd_change"请求远程更改口令漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: igniterealtime
product: Openfire
published: '2009-05-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/NESSh4i0XcLIR7YswESHhp4Rf1mneJ1PMkH6u3XyIpIs6VHKtbkg4JqVONIOTBKZ3CU9E0Ra6XPBLrXryG-X32fmZO18DwJM_3C4bfotrjaoauIW9JHWQU7Od5rB5Gwd5zVW2TDGojs7GZhRMkrk
references: []
---

# Igniterealtime Openfire jabber:iq:auth "passwd_change"请求远程更改口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/NESSh4i0XcLIR7YswESHhp4Rf1mneJ1PMkH6u3XyIpIs6VHKtbkg4JqVONIOTBKZ3CU9E0Ra6XPBLrXryG-X32fmZO18DwJM_3C4bfotrjaoauIW9JHWQU7Od5rB5Gwd5zVW2TDGojs7GZhRMkrk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：Openfire
- **收录日期**：2009-05-11
- **PoC 状态**：Not yet public

## 描述

Openfire（前称Wildfire）是IgniteRealtime社区的一款采用Java开发且基于XMPP（前称Jabber，即时通讯协议）的跨平台开源实时协作（RTC）服务器，它能够构建高效率的即时通信服务器，并支持上万并发用户数量。 Openfire没有正确地验证发送iq:auth请求的用户名是否属于发送请求的用户，远程攻击者可以通过向服务器发送jabber:iq:auth "passwd_change"请求更改其他用户的口令；此外Openfire没有正确地实现no password changes设置，即使控制台中禁止更改口令攻击者仍可通过发送jabber:iq:auth "passwd_change"请求手动更改口令。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
