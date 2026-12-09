---
title: Apache Shenyu存在任意用户添加漏洞
cve: ''
severity: 高危
type: 认证绕过/未认证
vendor: apache
product: Apache ShenYu
published: '2023-12-03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/22-YHAefCUQCIU7mRAemyxjZNcwjwuyaKo2tcLAKFsXuHqXERcEzxS5wvRszqjM9YAINP96uBv815MWSoeT2pLsxpDB_og
references:
- https://www.ddpoc.com/DVB-2023-5642.html
---

# Apache Shenyu存在任意用户添加漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/22-YHAefCUQCIU7mRAemyxjZNcwjwuyaKo2tcLAKFsXuHqXERcEzxS5wvRszqjM9YAINP96uBv815MWSoeT2pLsxpDB_og) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：认证绕过/未认证
- **影响产品**：Apache ShenYu
- **收录日期**：2023-12-03
- **PoC 状态**：Not yet public

## 描述

ShenYu（原名 Soul）是一款高性能，响应式的网关，同时也是应用于所有微服务场景的，可扩展、高性能、响应式的 API网关解决方案。该框架由于JWT认证的不正确使用，导致可以任意用户添加

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2023-5642.html
