---
title: Telesquare SKT LTE 路由器SDT-CS3B1-WebDAV漏洞
cve: ''
severity: 高危
type: 鉴权绕过
vendor: ''
product: Telesquare SKT LTE
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/GiBJv06Vnr8Z0VwqXYAeRsfAmh9EC6YDYh8Tp8tIqejt78zrY5O4RKgyB8IjhstX4J3x_hQojptYLCf3hoNWciQ9elESNbRN_IWi
references:
- https://www.ddpoc.com/DVB-2021-655.html
---

# Telesquare SKT LTE 路由器SDT-CS3B1-WebDAV漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/GiBJv06Vnr8Z0VwqXYAeRsfAmh9EC6YDYh8Tp8tIqejt78zrY5O4RKgyB8IjhstX4J3x_hQojptYLCf3hoNWciQ9elESNbRN_IWi) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：鉴权绕过
- **影响产品**：Telesquare SKT LTE
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】Telesquare SKT LTE Router 【涉及版本】Telesquare SKT LTE 路由器SDT-CS3B1 【漏洞描述】启用目录列表并允许使用危险的HTTP方法：PROPFIND，DELETE，MKCOL，PUT，MOVE，COPY，PROPPATCH，LOCK和UNLOCK。HTTPPUT方法通常用于上传用户提供的URL上保存在服务器上的数据。攻击者可以将任意可能有恶意的内容放入应用程序中。根据服务器的配置，这可能会导致服务器（通过上载服务器可执行代码）或其他攻击而受到危害。其他方法可用于删除/移动/覆盖/创建文件并导致拒绝服务方案和/或网络钓鱼攻击。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-655.html
