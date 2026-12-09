---
title: Esri Arcgis Server 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: ''
product: Esri ArcGIS
published: '2022-10-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/XzC9ZzGbJQhz8DH9SZu4jINZOVpaHXb-CE3-sJRxtFcKDZLsbegV4SQ9nl_U21HZmspjXmQcd7UUiGbir3wyog
references:
- https://stack.chaitin.com/vuldb/detail/3171c232-24fa-4269-a4f2-a025891cae3f
---

# Esri Arcgis Server 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/XzC9ZzGbJQhz8DH9SZu4jINZOVpaHXb-CE3-sJRxtFcKDZLsbegV4SQ9nl_U21HZmspjXmQcd7UUiGbir3wyog) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：Esri ArcGIS
- **收录日期**：2022-10-26
- **PoC 状态**：Not yet public

## 描述

Esri Arcgis Server是美国环境系统研究所（Esri）公司的一个面向Web的可用于提供地理位置服务的企业级软件平台。 Esri Arcgis Server 10.8.1版本和10.7.1版本存在安全漏洞，该漏洞源于某些地图服务配置中存在跨站脚本漏洞，专门制作的网络请求可以在受害者浏览器的上下文中执行任意JavaScript。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/3171c232-24fa-4269-a4f2-a025891cae3f
