---
title: 'thanos-prometheus-exposure: Thanos Prometheus Setup - Exposure'
cve: ''
severity: 高危
type: ''
vendor: ''
product: thanos-prometheus-exposure
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/thanos-prometheus-exposure.yaml
biupoc_url: https://poc.biu.life/ti/GmrZ6u5IYDFDM9JCA6NDEfD_MlW8gVdnYNd1uEJAz-xL9jCyHHUDHvbJXZjTRUzFLDTxtS0URqbYP3v-4Q1ZrvaK-D0cbw
references:
- https://s4e.io/tools/thanos-prometheus-exposure-scanner
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/thanos-prometheus-exposure.yaml
- https://thanos.io/
- https://thanos.io/tip/thanos/quick-tutorial.md/
- https://github.com/thanos-io/thanos
- https://oneuptime.com/blog/post/2026-01-25-prometheus-thanos-configuration/view
- https://blog.devgenius.io/thanos-prometheus-cost-effective-metric-system-0b4a231f4424
- https://prometheus-operator.dev/docs/platform/thanos/
- https://medium.com/@dast04/theory-monitoring-with-prometheus-thanos-part-1-2-8bc500a9c6a8
- https://aws.amazon.com/blogs/opensource/improving-ha-and-long-term-storage-for-prometheus-using-thanos-on-eks-with-s3/
---

# thanos-prometheus-exposure: Thanos Prometheus Setup - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/GmrZ6u5IYDFDM9JCA6NDEfD_MlW8gVdnYNd1uEJAz-xL9jCyHHUDHvbJXZjTRUzFLDTxtS0URqbYP3v-4Q1ZrvaK-D0cbw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：thanos-prometheus-exposure
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Thanos graph endpoint was detected.

## PoC

```yaml
id: thanos-prometheus-exposure

info:
  name: Thanos Prometheus Setup - Exposure
  author: DhiyaneshDk,righettod
  severity: high
  description: |
    Thanos graph endpoint was detected.
  reference:
    - https://thanos.io/
    - https://github.com/thanos-io/thanos
  metadata:
    verified: true
    max-request: 2
    shodan-query: title:"Thanos | Highly available Prometheus setup"
    fofa-query: icon_hash="29632872"
  tags: thanos,prometheus,exposure,setup,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/graph"
      - "{{BaseURL}}/classic/graph"

    stop-at-first-match: true
    matchers:
      - type: dsl
        dsl:
          - 'status_code == 200'
          - 'contains_all(body, "THANOS_COMPONENT", "THANOS_QUERY_URL") || contains_all(body, "<title>Thanos", "href=\"/classic/\">Thanos</a>")'
        condition: and
# digest: 4a0a004730450221008c0a80c97aa58454e301670862ca2e48c06efbe190ee90b99144afbc1e46987d02202b310f85fb9d0d018d030a221ecbd7296a8f2c62801cb88d3d192db5e728863a:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_thanos-prometheus-exposure-thanos-prometheus-setup-exposure.yaml`](../../pocs/2025/2025_thanos-prometheus-exposure-thanos-prometheus-setup-exposure.yaml)


## 参考链接

- https://s4e.io/tools/thanos-prometheus-exposure-scanner
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/thanos-prometheus-exposure.yaml
- https://thanos.io/
- https://thanos.io/tip/thanos/quick-tutorial.md/
- https://github.com/thanos-io/thanos
- https://oneuptime.com/blog/post/2026-01-25-prometheus-thanos-configuration/view
- https://blog.devgenius.io/thanos-prometheus-cost-effective-metric-system-0b4a231f4424
- https://prometheus-operator.dev/docs/platform/thanos/
- https://medium.com/@dast04/theory-monitoring-with-prometheus-thanos-part-1-2-8bc500a9c6a8
- https://aws.amazon.com/blogs/opensource/improving-ha-and-long-term-storage-for-prometheus-using-thanos-on-eks-with-s3/
