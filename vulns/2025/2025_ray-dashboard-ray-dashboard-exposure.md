---
title: 'ray-dashboard: Ray Dashboard Exposure'
cve: ''
severity: 高危
type: ''
vendor: ray_project
product: ray dashboard
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/ray-dashboard.yaml
biupoc_url: https://poc.biu.life/ti/dxq2UUHAudIDrqMhjltnenP40Iq6KkfbVmUkVvxzuJZwhoa_9ETj2zUStuy4XwPqPKEtnMo2
references:
- https://systemweakness.com/no-auth-no-problem-how-184-000-exposed-ray-dashboards-are-putting-ai-infrastructure-at-risk-fe737116afa8
- https://s4e.io/tools/ray-dashboard-exposure-scanner
- https://docs.ray.io/en/latest/cluster/configure-manage-dashboard.html
- https://docs.ray.io/en/latest/ray-observability/getting-started.html
- https://www.alibabacloud.com/help/en/ack/cloud-native-ai-suite/use-cases/local-access-ray-dashboard
- https://github.com/ray-project/ray/issues/39822
- https://www.scribd.com/document/750003702/nykaa
---

# ray-dashboard: Ray Dashboard Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/dxq2UUHAudIDrqMhjltnenP40Iq6KkfbVmUkVvxzuJZwhoa_9ETj2zUStuy4XwPqPKEtnMo2) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：ray dashboard
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ray Dashboard is exposed.

## PoC

```yaml
id: ray-dashboard

info:
  name: Ray Dashboard Exposure
  author: DhiyaneshDk
  severity: critical
  description: Ray Dashboard is exposed.
  classification:
    cpe: cpe:2.3:a:ray_project:ray:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: ray_project
    product: ray
    shodan-query:
      - http.favicon.hash:463802404
      - http.html:"ray dashboard"
    fofa-query:
      - icon_hash=463802404
      - body="ray dashboard"
  tags: misconfig,exposure,ray,discovery

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "Ray Dashboard"

      - type: status
        status:
          - 200
# digest: 4b0a00483046022100b20688720a1396f174caa2d73fe87afff2704dd5ea621f71e24d1f6dbc83fb02022100b76d60564aa4e182880965065484eafeea0be5020d01cccc76c97569083084d3:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_ray-dashboard-ray-dashboard-exposure.yaml`](../../pocs/2025/2025_ray-dashboard-ray-dashboard-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/ray-dashboard.yaml
- https://systemweakness.com/no-auth-no-problem-how-184-000-exposed-ray-dashboards-are-putting-ai-infrastructure-at-risk-fe737116afa8
- https://s4e.io/tools/ray-dashboard-exposure-scanner
- https://docs.ray.io/en/latest/cluster/configure-manage-dashboard.html
- https://docs.ray.io/en/latest/ray-observability/getting-started.html
- https://www.alibabacloud.com/help/en/ack/cloud-native-ai-suite/use-cases/local-access-ray-dashboard
- https://github.com/ray-project/ray/issues/39822
- https://www.scribd.com/document/750003702/nykaa
