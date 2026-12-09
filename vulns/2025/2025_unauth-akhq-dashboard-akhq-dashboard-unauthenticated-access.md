---
title: 'unauth-akhq-dashboard: AKHQ Dashboard - Unauthenticated Access'
cve: ''
severity: 高危
type: ''
vendor: ''
product: AKHQ Dashboard
published: '2025-12-02'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/unauth-akhq-dashboard.yaml
biupoc_url: https://poc.biu.life/ti/AZZMRji12xTSEkuFjFqCJqzhD_pIfueqXSmh3YuPNcN8Iry8TV6umnnH0QYRCZlaafUaSPQfN7dm4Tvp088rJXOkclfkyZ1ZoVHisA
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/unauth-akhq-dashboard.yaml
- https://github.com/projectdiscovery/nuclei-templates/releases
- https://akhq.io/docs/configuration/authentifications/
- https://github.com/tchiotludo/akhq/issues/268
- https://github.com/tchiotludo/akhq/issues/267
- https://stackoverflow.com/questions/76787677/kafka-ui-akhq-basic-user-authentication-doesnt-work
- https://akhq.io/docs/configuration/authentifications/basic-auth.html
---

# unauth-akhq-dashboard: AKHQ Dashboard - Unauthenticated Access

> 数据来源：[BiuPoC](https://poc.biu.life/ti/AZZMRji12xTSEkuFjFqCJqzhD_pIfueqXSmh3YuPNcN8Iry8TV6umnnH0QYRCZlaafUaSPQfN7dm4Tvp088rJXOkclfkyZ1ZoVHisA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：AKHQ Dashboard
- **收录日期**：2025-12-02
- **PoC 状态**：Public

## 描述

AKHQ Dashboard was detected and appeared to be accessible without authentication.

## PoC

```yaml
id: unauth-akhq-dashboard

info:
  name: AKHQ Dashboard - Unauthenticated Access
  author: DhiyaneshDk
  severity: high
  description: |
    AKHQ Dashboard was detected and appeared to be accessible without authentication.
  classification:
    cwe-id: CWE-200
  metadata:
    verified: true
    max-request: 1
  tags: akhq,misconfig,unauth,dashboard,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/api/me"

    matchers:
      - type: dsl
        dsl:
          - 'contains_all(body, "\"resources\":", "\"actions\":", "\"patterns\":", "\"clusters\":")'
          - 'status_code == 200'
        condition: and
# digest: 490a00463044022056abab72c798ca89cd7df86996587e61e92668055653d953d1d67c286f1f165302206db945843c976a59e25dfaaae871f70f03a3a8c632ad6dcbe2422ffe371857d8:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_unauth-akhq-dashboard-akhq-dashboard-unauthenticated-access.yaml`](../../pocs/2025/2025_unauth-akhq-dashboard-akhq-dashboard-unauthenticated-access.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/unauth-akhq-dashboard.yaml
- https://github.com/projectdiscovery/nuclei-templates/releases
- https://akhq.io/docs/configuration/authentifications/
- https://github.com/tchiotludo/akhq/issues/268
- https://github.com/tchiotludo/akhq/issues/267
- https://stackoverflow.com/questions/76787677/kafka-ui-akhq-basic-user-authentication-doesnt-work
- https://akhq.io/docs/configuration/authentifications/basic-auth.html
