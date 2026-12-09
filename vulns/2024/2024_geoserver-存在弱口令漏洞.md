---
title: GeoServer 存在弱口令漏洞
cve: ''
severity: 高危
type: 弱口令
vendor: geoserver
product: GeoServer
published: '2024-03-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/GeN_iU7BnK_GxIUlUlONESb9OpSaGZo2kH0x-cED8D1H-4aVtqVM6_HvJCNYCAbIPlEJ50Yy8tTddw
references: []
---

# GeoServer 存在弱口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/GeN_iU7BnK_GxIUlUlONESb9OpSaGZo2kH0x-cED8D1H-4aVtqVM6_HvJCNYCAbIPlEJ50Yy8tTddw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：弱口令
- **影响产品**：GeoServer
- **收录日期**：2024-03-22
- **PoC 状态**：Not yet public

## 描述

GeoServer的默认安装包含一个预定义的管理员账户，或者用户使用了容易猜测的账号密码。如果这些身份验证凭据未被更改，那么任何知道这些默认凭据的个人或实体都可以获得GeoServer的管理员权限。这种情况构成了一个严重的安全风险，因为它允许未经授权的访问者浏览敏感数据，修改系统设置或执行其他可能对系统造成破坏的操作。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
