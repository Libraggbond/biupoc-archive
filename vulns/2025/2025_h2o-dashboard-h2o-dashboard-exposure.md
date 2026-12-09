---
title: 'h2o-dashboard: H2O Dashboard - Exposure'
cve: ''
severity: 高危
type: ''
vendor: h2o
product: H2O Dashboard
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/h2o/h2o-dashboard.yaml
biupoc_url: https://poc.biu.life/ti/AiOfPT0z5t39B8Cu01xVpty0MBUABV_hLY6HC5kGWtjyJZRPQDrneJ-MlbMF9aCC_0H57tKEUA8
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/h2o/h2o-dashboard.yaml
- https://www.scribd.com/document/750003702/nykaa
- https://projectdiscovery.io/blog/nuclei-templates-april-2026
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.7.2
---

# h2o-dashboard: H2O Dashboard - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/AiOfPT0z5t39B8Cu01xVpty0MBUABV_hLY6HC5kGWtjyJZRPQDrneJ-MlbMF9aCC_0H57tKEUA8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：H2O Dashboard
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

H2o dashboard by default has no authentication and can lead to RCE on the host.

## PoC

```yaml
id: h2o-dashboard

info:
  name: H2O Dashboard - Exposure
  author: byt3bl33d3r
  severity: high
  description: |
    H2o dashboard by default has no authentication and can lead to RCE on the host.
  classification:
    cpe: cpe:2.3:a:h2o:h2o:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: h2o
    product: h2o
    shodan-query: title:"H2O Flow"
  tags: misconfig,exposure,h2o,ml,unauth,discovery

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    redirects: true
    max-redirects: 2

    matchers-condition: and
    matchers:
      - type: word
        part: header
        words:
          - "X-H2o-Build-Project-Version"
          - "X-H2o-Cluster-Id"
        condition: and

      - type: word
        part: body
        words:
          - "H2O Flow"

      - type: status
        status:
          - 200
# digest: 4a0a004730450220799bd8d2cc5bbfc47e1c99fcc4422aca0595c006ad820287a2c1e6de564faacf022100dd6256609cf413b4c07fd41ecc656f5b5701964c35636f834fcbf00dd25d4dee:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_h2o-dashboard-h2o-dashboard-exposure.yaml`](../../pocs/2025/2025_h2o-dashboard-h2o-dashboard-exposure.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/h2o/h2o-dashboard.yaml
- https://www.scribd.com/document/750003702/nykaa
- https://projectdiscovery.io/blog/nuclei-templates-april-2026
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.7.2
