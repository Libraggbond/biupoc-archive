---
title: Zimbra Collaboration Memcached CRLF 注入漏洞
cve: ''
severity: 中危
type: Other
vendor: zimbra
product: Zimbra
published: '2024-02-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/i0z_-TBQlMgXigV_JWOhiRw00bma8ICN79-WXaVJ9xxSvm-ur92M2SD7A22x8GLGfc765RTC9MbFGw8H43DP4xfSMqd7pr4Bxw
references: []
---

# Zimbra Collaboration Memcached CRLF 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/i0z_-TBQlMgXigV_JWOhiRw00bma8ICN79-WXaVJ9xxSvm-ur92M2SD7A22x8GLGfc765RTC9MbFGw8H43DP4xfSMqd7pr4Bxw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：Other
- **影响产品**：Zimbra
- **收录日期**：2024-02-22
- **PoC 状态**：Not yet public

## 描述

Zimbra Collaboration服务器存在CRLF注入漏洞，此漏洞是使用Memcached执行路由缓存时，对HTTP请求URI及头部值中的CRLF字符过滤不充分导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
