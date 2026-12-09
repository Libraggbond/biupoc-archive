---
title: 'jaeger-ui-dashboard: Jaeger UI'
cve: ''
severity: 低危
type: ''
vendor: jaegertracing
product: Jaeger UI
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/jaeger-ui-dashboard.yaml
biupoc_url: https://poc.biu.life/ti/U-TDPwyKtj_vWAfTKPjrJm4DbZJijPLFZ3GZJUAQOwKHOwzD4buyDPv3PhI2WPUtFb6h
references:
- https://github.com/jaegertracing/jaeger-ui
- https://www.jaegertracing.io/docs/1.76/deployment/frontend-ui/
- https://www.jaegertracing.io/docs/2.dev/deployment/frontend-ui/
- https://www.jaegertracing.io/
- https://jaeger.demo.jaegertracing.io/
- https://sourceforge.net/projects/jaeger-ui.mirror/
- https://dohost.us/index.php/2025/09/30/visualizing-trace-data-and-service-dependencies-in-jaeger-ui/
- https://openobserve.ai/blog/tracing-made-easy-a-beginners-guide-to-jaeger-and-distributed-systems/
- https://www.jaegertracing.io/docs/2.17/deployment/frontend-ui/
---

# jaeger-ui-dashboard: Jaeger UI

> 数据来源：[BiuPoC](https://poc.biu.life/ti/U-TDPwyKtj_vWAfTKPjrJm4DbZJijPLFZ3GZJUAQOwKHOwzD4buyDPv3PhI2WPUtFb6h) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Jaeger UI
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Jaeger UI dashboard is exposed.

## PoC

```yaml
id: jaeger-ui-dashboard

info:
  name: Jaeger UI
  author: dhiyaneshDK,righettod
  severity: low
  description: Jaeger UI dashboard is exposed.
  reference:
    - https://www.jaegertracing.io/
  classification:
    cpe: cpe:2.3:a:jaegertracing:jaeger_ui:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: jaegertracing
    product: jaeger_ui
    shodan-query: http.title:"Jaeger UI"
  tags: misconfig,discovery

http:
  - method: GET
    path:
      - '{{BaseURL}}/search'
      - '{{BaseURL}}/api/services'

    stop-at-first-match: true
    matchers:
      - type: dsl
        dsl:
          - 'status_code == 200'
          - 'contains_any(to_lower(body), "<title>jaeger ui", "jaeger_version", "jaeger_config_js", "jaeger-ui-root", "jaeger-query")'
        condition: and

    extractors:
      - type: regex
        part: body
        group: 1
        regex:
          - '(?i)"gitVersion":\s*"([a-z0-9.]+)"'
# digest: 4b0a00483046022100e00c27937df26cbd075e390d01073d8ba2b3eb50aa9c5ee8cd2b3c2827bcea20022100d7a0c9514006277f7a59c37b8e4118ce10b1df28132bf44ab4ee9b51aa9385f3:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_jaeger-ui-dashboard-jaeger-ui.yaml`](../../pocs/2025/2025_jaeger-ui-dashboard-jaeger-ui.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/jaeger-ui-dashboard.yaml
- https://github.com/jaegertracing/jaeger-ui
- https://www.jaegertracing.io/docs/1.76/deployment/frontend-ui/
- https://www.jaegertracing.io/docs/2.dev/deployment/frontend-ui/
- https://www.jaegertracing.io/
- https://jaeger.demo.jaegertracing.io/
- https://sourceforge.net/projects/jaeger-ui.mirror/
- https://dohost.us/index.php/2025/09/30/visualizing-trace-data-and-service-dependencies-in-jaeger-ui/
- https://openobserve.ai/blog/tracing-made-easy-a-beginners-guide-to-jaeger-and-distributed-systems/
- https://www.jaegertracing.io/docs/2.17/deployment/frontend-ui/
