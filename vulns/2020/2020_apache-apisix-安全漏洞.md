---
title: Apache Apisix 安全漏洞
cve: ''
severity: 中危
type: 其他
vendor: apache
product: Apache APISIX
published: '2020-12-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/CCZFxinmzW28A8KLlqVl6e5T330WtKZbAl1rcEE9VAGOFsU_qX2ytnterDS7zqDCyVZ9
references:
- https://stack.chaitin.com/vuldb/detail/5f4acd21-be90-407f-be32-04d82a28ad88
---

# Apache Apisix 安全漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/CCZFxinmzW28A8KLlqVl6e5T330WtKZbAl1rcEE9VAGOFsU_qX2ytnterDS7zqDCyVZ9) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：其他
- **影响产品**：Apache APISIX
- **收录日期**：2020-12-08
- **PoC 状态**：Not yet public

## 描述

Apache Apisix是Apache基金会的一个云原生的微服务API网关服务。该软件基于 OpenResty 和 etcd 来实现，具备动态路由和插件热加载，适合微服务体系下的 API 管理。 Apache APISIX 存在安全漏洞，该漏洞源于用户启用了管理API并删除了管理API访问IP限制规则。最终，默认令牌被允许访问APISIX管理数据。以下产品及版本受到影响：1.2版本，1.3版本，1.4版本，1.5版本。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/5f4acd21-be90-407f-be32-04d82a28ad88
