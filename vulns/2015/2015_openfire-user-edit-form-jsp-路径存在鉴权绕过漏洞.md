---
title: Openfire /user-edit-form.jsp 路径存在鉴权绕过漏洞
cve: ''
severity: 中危
type: 鉴权绕过
vendor: igniterealtime
product: Openfire
published: '2015-10-05'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/1jdW8EJSXTTlqfAJ9ioPo1yLzjUhGReinrRmEbtrJyqguxK787vLk8dPXeQLvF-BJiH0-TAg8BRYMYbhoZVWv9k-XHb0hZBUZldmWPu7bM6vuEb2mwU
references:
- https://stack.chaitin.com/vuldb/detail/6eb47dd3-48ac-47ad-b0d4-804468435c8b
---

# Openfire /user-edit-form.jsp 路径存在鉴权绕过漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/1jdW8EJSXTTlqfAJ9ioPo1yLzjUhGReinrRmEbtrJyqguxK787vLk8dPXeQLvF-BJiH0-TAg8BRYMYbhoZVWv9k-XHb0hZBUZldmWPu7bM6vuEb2mwU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：鉴权绕过
- **影响产品**：Openfire
- **收录日期**：2015-10-05
- **PoC 状态**：Not yet public

## 描述

Ignite Realtime Openfire（前称Wildfire）是IgniteRealtime社区的一款采用Java开发且基于XMPP（前称Jabber，即时通讯协议）的跨平台开源实时协作（RTC）服务器，它能够构建高效率的即时通信服务器，并支持上万并发用户数量。 Ignite Realtime Openfire 3.10.2版本中存在安全漏洞，该漏洞源于user-edit-form.jsp脚本没有充分过滤‘isadmin’参数。远程攻击者可利用该漏洞获取管理员访问权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/6eb47dd3-48ac-47ad-b0d4-804468435c8b
