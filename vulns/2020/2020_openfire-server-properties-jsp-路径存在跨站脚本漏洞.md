---
title: Openfire /server-properties.jsp 路径存在跨站脚本漏洞
cve: ''
severity: 低危
type: XSS
vendor: igniterealtime
product: Openfire
published: '2020-09-02'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/4EPCmwKTVEfbkeP5pKM6YX5oV152Jje8H3h_YV0wiD7_dekdK3FLf6YUXlflcn-p2ZDNKIOp2zbWz7tLdVkbs4jLlo9gyG3YrbfDgPSL47EjhMh_iBVhJoA
references: []
---

# Openfire /server-properties.jsp 路径存在跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/4EPCmwKTVEfbkeP5pKM6YX5oV152Jje8H3h_YV0wiD7_dekdK3FLf6YUXlflcn-p2ZDNKIOp2zbWz7tLdVkbs4jLlo9gyG3YrbfDgPSL47EjhMh_iBVhJoA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **漏洞类型**：XSS
- **影响产品**：Openfire
- **收录日期**：2020-09-02
- **PoC 状态**：Not yet public

## 描述

Ignite Realtime Openfire是Ignite Realtime社区的一款采用Java开发且基于XMPP（前称Jabber，即时通讯协议）的跨平台开源实时协作（RTC）服务器，它能够构建高效率的即时通信服务器，并支持上万并发用户数量。 Ignite Realtime Openfire 4.5.1版本中存在跨站脚本漏洞，该漏洞源于WEB应用缺少对客户端数据的正确验证。攻击者可利用该漏洞执行客户端代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
