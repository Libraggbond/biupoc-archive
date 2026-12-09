---
title: TP-Link TL-WR840N/TL-WR841N 路由器认证绕过漏洞
cve: ''
severity: 高危
type: 认证绕过/未认证
vendor: tp-link
product: TP-Link TL-WR840N
published: '2021-12-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/5whtWwvFcx8MxC6-BPDpAzMTK6gofqff660hDJCLdYclBH2gytvvROJMY6AaSjM_U05wAp5svVhQWCWej8T8AV6v4w8xfwXtQJhCZw
references:
- https://www.ddpoc.com/DVB-2021-3126.html
---

# TP-Link TL-WR840N/TL-WR841N 路由器认证绕过漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/5whtWwvFcx8MxC6-BPDpAzMTK6gofqff660hDJCLdYclBH2gytvvROJMY6AaSjM_U05wAp5svVhQWCWej8T8AV6v4w8xfwXtQJhCZw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：认证绕过/未认证
- **影响产品**：TP-Link TL-WR840N
- **收录日期**：2021-12-14
- **PoC 状态**：Not yet public

## 描述

TL-WR840N 和 TL-WR841N 的 WEB 服务提供了 CGI，这允许用户通过 CGI 对路由器执行部分操作。正常情况下，用户在通过 CGI操作路由器时，路由器会首先对用户的身份进行认证，如果不是合法用户，路由器会返回 403 页面。但是如果请求中包含了特定的 HTTPReferer，就可以绕过认证阶段，直接执行用户请求的操作。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-3126.html
