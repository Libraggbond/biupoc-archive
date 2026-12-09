---
title: 统一权限登录server.keystore信息泄漏漏洞
cve: ''
severity: 中危
type: 信息泄漏
vendor: ''
product: Gin
published: '2021-01-28'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/saUO5sFKzzknNwY25btHo8ouui5HLZiwWMwVhRd8A3o3mkELEPjRboQ355Q2j9cprFALCL6Cfr5RM3OW0z9pwbjWYVXuk-gmKkzxYg
references:
- https://www.ddpoc.com/DVB-2021-2284.html
---

# 统一权限登录server.keystore信息泄漏漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/saUO5sFKzzknNwY25btHo8ouui5HLZiwWMwVhRd8A3o3mkELEPjRboQ355Q2j9cprFALCL6Cfr5RM3OW0z9pwbjWYVXuk-gmKkzxYg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：信息泄漏
- **影响产品**：Gin
- **收录日期**：2021-01-28
- **PoC 状态**：Not yet public

## 描述

国网统一权限登录server.keystore信息泄漏，使用该keystore文件，可对通信流量进行解密，使ssl加密形同虚设，造成严重信息泄露

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-2284.html
