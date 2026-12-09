---
title: 'unauth-kubecost: KubeCost - Unauthenticated Dashboard Exposure'
cve: ''
severity: 中危
type: ''
vendor: ''
product: KubeCost
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/unauth-kubecost.yaml
biupoc_url: https://poc.biu.life/ti/iTNNt96o7qF8Z6NXJh5gI6_k9rHlRw-Z-5TATErVEuoXWCO8MzN9hDfFn9AioHBjKDgwaY3zSGsx56pQuP_CuO1CxccU8Rm6wxKzIiDM9z4
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/unauth-kubecost.yaml
- https://mygit.osfipin.com/release/78768129
- https://github.com/projectdiscovery/nuclei-templates
---

# unauth-kubecost: KubeCost - Unauthenticated Dashboard Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/iTNNt96o7qF8Z6NXJh5gI6_k9rHlRw-Z-5TATErVEuoXWCO8MzN9hDfFn9AioHBjKDgwaY3zSGsx56pQuP_CuO1CxccU8Rm6wxKzIiDM9z4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：KubeCost
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

KubeCost Dashboard is exposed to external users.

## PoC

```yaml
id: unauth-kubecost

info:
  name: KubeCost - Unauthenticated Dashboard Exposure
  author: pussycat0x
  severity: medium
  description: KubeCost Dashboard is exposed to external users.
  reference:
    - https://www.facebook.com/photo?fbid=470414125129112&set=pcb.470413798462478
  metadata:
    verified: true
    max-request: 1
    shodan-query: title:kubecost
  tags: misconfig,exposure,unauth,kubecost,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/overview.html'

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "<title>Cluster Overview | Kubecost</title>"
          - "<title>Kubecost</title>"
        condition: or

      - type: word
        part: header
        words:
          - text/html

      - type: status
        status:
          - 200
# digest: 4b0a004830460221009f3f8817cb501a08183ae97f667357acb4e8539f138a5f4f8e0c9df8366ba54e0221008a2bcdf99e8a37444af1a947c6595341b28f430ff79e47e06019d733310212f2:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_unauth-kubecost-kubecost-unauthenticated-dashboard-exposure.yaml`](../../pocs/2025/2025_unauth-kubecost-kubecost-unauthenticated-dashboard-exposure.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/unauth-kubecost.yaml
- https://mygit.osfipin.com/release/78768129
- https://github.com/projectdiscovery/nuclei-templates
