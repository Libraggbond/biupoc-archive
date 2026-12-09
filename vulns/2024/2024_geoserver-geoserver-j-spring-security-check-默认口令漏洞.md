---
title: GeoServer /geoserver/j_spring_security_check 默认口令漏洞
cve: ''
severity: 中危
type: 默认口令,两高一弱
vendor: geoserver
product: GeoServer
published: '2024-09-30'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/94m9ftBkoscV8sX6QsRJceigRPe6CLwjM7BC-OyrgxaqeUbYNWdX8ScvgRmK1sk7SNky8bnTvENJYeqhOyNQR3k9uU_DfD_IIber3MXZ88F_RQQWtoZb
references: []
---

# GeoServer /geoserver/j_spring_security_check 默认口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/94m9ftBkoscV8sX6QsRJceigRPe6CLwjM7BC-OyrgxaqeUbYNWdX8ScvgRmK1sk7SNky8bnTvENJYeqhOyNQR3k9uU_DfD_IIber3MXZ88F_RQQWtoZb) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：默认口令,两高一弱
- **影响产品**：GeoServer
- **收录日期**：2024-09-30
- **PoC 状态**：Not yet public

## 描述

GeoServer是一个属于地理信息系统领域，遵守OpenGIS Web 服务器规范的开源软件服务器。 GeoServer可以发布任意存储在任何遵守开放标准的空间数据源中的数据（shp、tif等），并允许用户对特征数据进行更新、删除、插入操作，通过GeoServer 可以比较容易的在用户之间共享空间地理信息数据，该应用存在默认口令，攻击者可以登录该系统获取敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
