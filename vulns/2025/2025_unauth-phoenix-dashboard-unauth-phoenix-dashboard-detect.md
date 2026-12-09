---
title: 'unauth-phoenix-dashboard: Unauth Phoenix Dashboard - Detect'
cve: ''
severity: 高危
type: ''
vendor: ''
product: phoenix-dashboard
published: '2025-12-02'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/unauth-phoenix-dashboard.yaml
biupoc_url: https://poc.biu.life/ti/TxmoFRm1hhfZB_57mWxiFZeMSoiy8shi3R_vo2hsqqUahosI0BQ2kcl_LMwPqR3gGjP7jZrvv6qXfda_3Ev8zBJklTch
references:
- https://github.com/projectdiscovery/nuclei-templates/releases
- https://github.com/projectdiscovery/nuclei-templates
- https://t3rry1ng.com/blog/nuclei-poc-2025-11-28
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.3
---

# unauth-phoenix-dashboard: Unauth Phoenix Dashboard - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/TxmoFRm1hhfZB_57mWxiFZeMSoiy8shi3R_vo2hsqqUahosI0BQ2kcl_LMwPqR3gGjP7jZrvv6qXfda_3Ev8zBJklTch) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：phoenix-dashboard
- **收录日期**：2025-12-02
- **PoC 状态**：Public

## 描述

Phoenix Dashboard was detected and appeared to be accessible without authentication.

## PoC

```yaml
id: unauth-phoenix-dashboard

info:
  name: Unauth Phoenix Dashboard - Detect
  author: DhiyaneshDk
  severity: high
  description: |
    Phoenix Dashboard was detected and appeared to be accessible without authentication.
  classification:
    cwe-id: CWE-200
  metadata:
    verified: true
    max-request: 1
    shodan-query: http.favicon.hash:-1338105374
  tags: phoenix,misconfig,unauth,dashboard,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/settings/general"

    matchers:
      - type: dsl
        dsl:
          - 'contains_all(body, "<title>Phoenix</title>","AI Observability")'
          - 'status_code == 200'
        condition: and
# digest: 490a0046304402203a250a5c42fe73c3d2a5f22d4dd7060b1f6d8fb9fe0e31c4d66959a9cc4285eb022079dca40d3fc5f9e23b7081da90505896dec19b09c6c1dd1e1573646633e67a04:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_unauth-phoenix-dashboard-unauth-phoenix-dashboard-detect.yaml`](../../pocs/2025/2025_unauth-phoenix-dashboard-unauth-phoenix-dashboard-detect.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/unauth-phoenix-dashboard.yaml
- https://github.com/projectdiscovery/nuclei-templates/releases
- https://github.com/projectdiscovery/nuclei-templates
- https://t3rry1ng.com/blog/nuclei-poc-2025-11-28
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.3
