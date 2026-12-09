---
title: Apache APISIX 安全漏洞
cve: ''
severity: 严重
type: 其他
vendor: apache
product: Apache APISIX
published: '2022-02-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/woVEqqMmIxntR66nmrJ2GJQQ0R23KLQlq_TJP74owcoGky60DEwl3iHC4XQwvPI539fh
references:
- https://stack.chaitin.com/vuldb/detail/d5cfb12e-f9d6-45bd-b57f-f6234fb4a02a
---

# Apache APISIX 安全漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/woVEqqMmIxntR66nmrJ2GJQQ0R23KLQlq_TJP74owcoGky60DEwl3iHC4XQwvPI539fh) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：其他
- **影响产品**：Apache APISIX
- **收录日期**：2022-02-21
- **PoC 状态**：Not yet public

## 描述

Apache Apisix是美国阿帕奇（Apache）基金会的一个云原生的微服务API网关服务。该软件基于 OpenResty 和 etcd 来实现，具备动态路由和插件热加载，适合微服务体系下的 API 管理。 Apache APISIX 中存在安全漏洞，该漏洞源于产品的batch-requests插件未对用户的批处理请求进行有效限制。攻击者可通过该漏洞绕过Admin Api的限制。 以下产品及版本受到影响：Apache APISIX 2.10.4 之前版本、Apache APISIX 2.12.1 之前版本。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/d5cfb12e-f9d6-45bd-b57f-f6234fb4a02a
