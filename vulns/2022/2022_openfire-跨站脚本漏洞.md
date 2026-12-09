---
title: Openfire 跨站脚本漏洞
cve: ''
severity: 低危
type: XSS
vendor: igniterealtime
product: Openfire
published: '2022-02-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/4z2214nbRghx9_Lh6UNUze13a0tOlalqh_oJif6n1ZlJ4hdj3EQEe753H5deQtnO_MOiTsMN
references: []
---

# Openfire 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/4z2214nbRghx9_Lh6UNUze13a0tOlalqh_oJif6n1ZlJ4hdj3EQEe753H5deQtnO_MOiTsMN) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **漏洞类型**：XSS
- **影响产品**：Openfire
- **收录日期**：2022-02-08
- **PoC 状态**：Not yet public

## 描述

Openfire（前称Wildfire）是IgniteRealtime社区的一款采用Java开发且基于XMPP（前称Jabber，即时通讯协议）的跨平台开源实时协作（RTC）服务器，它能够构建高效率的即时通信服务器，并支持上万并发用户数量。 Openfire中存在跨站脚本漏洞，该漏洞源于程序没有充分过滤用户提交的输入。当用户浏览受影响的网站时，其浏览器将执行攻击者提供的任意脚本代码。这可能导致攻击者窃取基于cookie的身份验证并发起其它攻击。Openfire 3.6.4版本中存在漏洞，其他版本也可能受到影响。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
