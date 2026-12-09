---
title: Openfire /setup-datasource-standard.jsp 路径存在跨站脚本漏洞
cve: ''
severity: 低危
type: XSS
vendor: igniterealtime
product: Openfire
published: '2020-03-20'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/vjNSeugl6ucg3640O-lfgUoXVF6j5W8AnIb9fcYRVVu4rtguMaP_CkPdZYElike3pAs78eO5n-108vSI2JPiKwSsOJ86GTWb_wrswp7KhZcP0_wOUoJoQLPzDFP_xEDkcw
references: []
---

# Openfire /setup-datasource-standard.jsp 路径存在跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/vjNSeugl6ucg3640O-lfgUoXVF6j5W8AnIb9fcYRVVu4rtguMaP_CkPdZYElike3pAs78eO5n-108vSI2JPiKwSsOJ86GTWb_wrswp7KhZcP0_wOUoJoQLPzDFP_xEDkcw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **漏洞类型**：XSS
- **影响产品**：Openfire
- **收录日期**：2020-03-20
- **PoC 状态**：Not yet public

## 描述

Ignite Realtime Openfire是Ignite Realtime社区的一款采用Java开发且基于XMPP（前称Jabber，即时通讯协议）的跨平台开源实时协作（RTC）服务器，它能够构建高效率的即时通信服务器，并支持上万并发用户数量。 Ignite Realtime Openfire 4.4.1版本中存在跨站脚本漏洞。该漏洞源于WEB应用缺少对客户端数据的正确验证。攻击者可利用该漏洞执行客户端代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
