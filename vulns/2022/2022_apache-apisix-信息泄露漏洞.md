---
title: Apache Apisix 信息泄露漏洞
cve: ''
severity: 中危
type: 敏感信息泄露
vendor: apache
product: Apache APISIX
published: '2022-05-05'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/15Sj-OALVVJwaqBxrwWsxzodTsTosN8F-biOmq70WZoy1QawJ_0UyUkEvvrqvF0FHNfQh5ZSO6rv-mk
references: []
---

# Apache Apisix 信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/15Sj-OALVVJwaqBxrwWsxzodTsTosN8F-biOmq70WZoy1QawJ_0UyUkEvvrqvF0FHNfQh5ZSO6rv-mk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：敏感信息泄露
- **影响产品**：Apache APISIX
- **收录日期**：2022-05-05
- **PoC 状态**：Not yet public

## 描述

Apache Apisix是美国阿帕奇（Apache）基金会的一个云原生的微服务API网关服务。该软件基于 OpenResty 和 etcd 来实现，具备动态路由和插件热加载，适合微服务体系下的 API 管理。 Apache Apisix 3.13.1之前版本存在安全漏洞，攻击者可以通过向受 jwt-auth 插件保护的路由发送不正确的 JSON Web Token利用该漏洞通过错误消息响应获取插件配置的机密。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
