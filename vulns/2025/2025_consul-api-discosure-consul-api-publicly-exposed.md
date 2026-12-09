---
title: 'consul-api-discosure: Consul API publicly exposed'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Consul API
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/vulnerability/consul-api-discosure.yaml
biupoc_url: https://poc.biu.life/ti/mie2aD-58i7A7CiwaLyDqRFJKGXjRgVWkloxFy1cDy711l1ubw5tYYKiiKx_Dmbp56WHz8rrCjvdFGy3dJa51C-lMW63Og
references:
- https://www.acunetix.com/vulnerabilities/web/consul-api-publicly-exposed/
- https://www.hashicorp.com/en/blog/protecting-consul-from-rce-risk-in-specific-configurations
- https://lab.wallarm.com/consul-by-hashicorp-from-infoleak-to-rce/
---

# consul-api-discosure: Consul API publicly exposed

> 数据来源：[BiuPoC](https://poc.biu.life/ti/mie2aD-58i7A7CiwaLyDqRFJKGXjRgVWkloxFy1cDy711l1ubw5tYYKiiKx_Dmbp56WHz8rrCjvdFGy3dJa51C-lMW63Og) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Consul API
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Consul is a service networking solution to automate network configurations, discover services, and enable secure connectivity across any cloud or runtime.Consul API is designed to be accessed inside trusted environments. It's not recommended to have Consul API publicly accessible.

## PoC

```yaml
id: consul-api-discosure

info:
  name: Consul API publicly exposed
  author: zan8in
  severity: high
  verified: true
  description: |-
    Consul is a service networking solution to automate network configurations, discover services, and enable secure connectivity across any cloud or runtime.
    Consul API is designed to be accessed inside trusted environments. It's not recommended to have Consul API publicly accessible.
  tags: consul,api,disclosure
  created: 2025/07/17

rules:
  r0:
    request:
      method: GET
      path: /v1/agent/self
    expression: |
      response.status == 200 && 
      response.headers["content-type"].contains("application/json") &&
      response.body.bcontains(b'"Config":') &&
      response.body.bcontains(b'"DebugConfig":') &&
      response.body.bcontains(b'"Telemetry":')
expression: r0()
```

独立文件：[`pocs/2025/2025_consul-api-discosure-consul-api-publicly-exposed.yaml`](../../pocs/2025/2025_consul-api-discosure-consul-api-publicly-exposed.yaml)


## 参考链接

- 来源：https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/vulnerability/consul-api-discosure.yaml
- https://www.acunetix.com/vulnerabilities/web/consul-api-publicly-exposed/
- https://www.hashicorp.com/en/blog/protecting-consul-from-rce-risk-in-specific-configurations
- https://lab.wallarm.com/consul-by-hashicorp-from-infoleak-to-rce/
