---
title: 'grafana-loki-api-exposure: Grafana Loki - Unauthenticated API Access'
cve: ''
severity: 中危
type: ''
vendor: grafana
product: loki
published: '2026-09-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/apis/grafana-loki-api-exposure.yaml
biupoc_url: https://poc.biu.life/ti/8N5MWpY-F4g10oRN8WWJE45NSj-webKqtTTGvXuX0-LSWmA6dz_iGVFp2KQzmf853WGCdw_pbxLDON5eSlKpTIXmfSx1z4TZaDF3J2Jy-U8L-bfH4mg
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/apis/grafana-loki-api-exposure.yaml
---

# grafana-loki-api-exposure: Grafana Loki - Unauthenticated API Access

> 数据来源：[BiuPoC](https://poc.biu.life/ti/8N5MWpY-F4g10oRN8WWJE45NSj-webKqtTTGvXuX0-LSWmA6dz_iGVFp2KQzmf853WGCdw_pbxLDON5eSlKpTIXmfSx1z4TZaDF3J2Jy-U8L-bfH4mg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：loki
- **收录日期**：2026-09-01
- **PoC 状态**：Public

## 描述

Grafana Loki API is accessible without authentication, allowing unauthorized access to log streams.

## PoC

```yaml
id: grafana-loki-api-exposure

info:
  name: Grafana Loki - Unauthenticated API Access
  author: RootKaito
  severity: medium
  description: |
    Grafana Loki API is accessible without authentication, allowing unauthorized access to log streams.
  reference:
    - https://grafana.com/docs/loki/latest/operations/authentication/
    - https://grafana.com/docs/loki/latest/reference/loki-http-api/
  classification:
    cpe: cpe:2.3:a:grafana:loki:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: grafana
    product: loki
  tags: exposure,loki,grafana,unauth,misconfig

http:
  - method: GET
    path:
      - "{{BaseURL}}/loki/api/v1/labels"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - '"status":"success"'

      - type: status
        status:
          - 200

    extractors:
      - type: json
        name: labels
        json:
          - ".data"
# digest: 4b0a00483046022100b09aed011c41686dd6d94523408db022a0d917664540d65d4567b9afee9dc735022100929e5256db3e90cd313a9ca5f43179c9cbae7e05352867b5595521fca7f7a123:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_grafana-loki-api-exposure-grafana-loki-unauthenticated-api-access.yaml`](../../pocs/2026/2026_grafana-loki-api-exposure-grafana-loki-unauthenticated-api-access.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/apis/grafana-loki-api-exposure.yaml
