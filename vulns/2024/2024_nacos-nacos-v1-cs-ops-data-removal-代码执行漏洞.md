---
title: NACOS /nacos/v1/cs/ops/data/removal 代码执行漏洞
cve: ''
severity: 严重
type: 代码执行
vendor: alibaba
product: NACOS
published: '2024-07-16'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/jOn0YA9NncX3pvuCt5SXWKzcGY65QkeK-8fv0oOW08v8Jn9rzkqUUzAr30NYClLh57AGxLR2ndKwtDA0JmMzFhIa94xdhc6qqpFlv1IV2w
references:
- https://gobysec.net/updates#NACOS
---

# NACOS /nacos/v1/cs/ops/data/removal 代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/jOn0YA9NncX3pvuCt5SXWKzcGY65QkeK-8fv0oOW08v8Jn9rzkqUUzAr30NYClLh57AGxLR2ndKwtDA0JmMzFhIa94xdhc6qqpFlv1IV2w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：代码执行
- **影响产品**：NACOS
- **收录日期**：2024-07-16
- **PoC 状态**：Not yet public

## 描述

NACOS 是阿里巴巴推出来的一个新开源项目，是一个更易于构建云原生应用的动态服务发现、配置管理和服务管理平台。致力于帮助发现、配置和管理微服务。Nacos 提供了一组简单易用的特性集，可以快速实现动态服务发现、服务配置、服务元数据及流量管理。NACOS&nbsp;/nacos/v1/cs/ops/data/removal 存在代码执行漏洞，攻击者可以通过该漏洞在服务器端任意执行代码，写入后门，获取服务器权限，进而控制整个web服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#NACOS
