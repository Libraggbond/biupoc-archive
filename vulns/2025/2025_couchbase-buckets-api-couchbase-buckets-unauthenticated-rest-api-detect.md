---
title: 'couchbase-buckets-api: Couchbase Buckets Unauthenticated REST API - Detect'
cve: ''
severity: 中危
type: ''
vendor: ''
product: couchbase buckets
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/apis/couchbase-buckets-api.yaml
biupoc_url: https://poc.biu.life/ti/w0wrlEK4Ahp1Ht-YvuQAOOM1yOHgZGbQpDeKcjWqZwyY-DSkzB6WTFyRto0KDV41E8GSuZ0u_cNDDR48IR4KHOIohbp0uc46JR97xY-bdHnOL-urdn1H
references:
- https://github.com/ping-0day/templates/blob/main/couchbase-buckets-rest-api.yaml
- https://github.com/Vulker111/JS-SCAN/blob/main/couchbase-buckets-api.yaml
- https://docs.couchbase.com/server/current/rest-api/rest-bucket-intro.html
- https://docs.couchbase.com/server/current/rest-api/rest-buckets-summary.html
- https://github.com/projectdiscovery/nuclei-templates/issues/12764
---

# couchbase-buckets-api: Couchbase Buckets Unauthenticated REST API - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/w0wrlEK4Ahp1Ht-YvuQAOOM1yOHgZGbQpDeKcjWqZwyY-DSkzB6WTFyRto0KDV41E8GSuZ0u_cNDDR48IR4KHOIohbp0uc46JR97xY-bdHnOL-urdn1H) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：couchbase buckets
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Couchbase Buckets REST API without authentication was detected.

## PoC

```yaml
id: couchbase-buckets-api

info:
  name: Couchbase Buckets Unauthenticated REST API - Detect
  author: geeknik
  severity: medium
  description: Couchbase Buckets REST API without authentication was detected.
  reference:
    - https://docs.couchbase.com/server/current/rest-api/rest-bucket-intro.html
    - https://www.elastic.co/guide/en/beats/metricbeat/current/metricbeat-metricset-couchbase-bucket.html
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N
    cvss-score: 5.3
    cwe-id: CWE-200
  metadata:
    max-request: 1
  tags: exposure,couchbase,discovery

http:
  - method: GET
    path:
      - "{{BaseURL}}/pools/default/buckets"

    matchers-condition: and
    matchers:
      - type: status
        status:
          - 200

      - type: word
        words:
          - '"couchbase":'
          - '"bucket":'
          - '"data":'
        condition: and

      - type: word
        part: header
        words:
          - 'application/json'
# digest: 4a0a00473045022100d557cd70886daff1b7f89dd4a20fa35ae77b8a2ee03d362b885bd9e62c92211a0220045f5b50d06fd202442f74a46ccb19f99e226c18a194ab5afb85ff7f024eb74e:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_couchbase-buckets-api-couchbase-buckets-unauthenticated-rest-api-detect.yaml`](../../pocs/2025/2025_couchbase-buckets-api-couchbase-buckets-unauthenticated-rest-api-detect.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/apis/couchbase-buckets-api.yaml
- https://github.com/ping-0day/templates/blob/main/couchbase-buckets-rest-api.yaml
- https://github.com/Vulker111/JS-SCAN/blob/main/couchbase-buckets-api.yaml
- https://docs.couchbase.com/server/current/rest-api/rest-bucket-intro.html
- https://docs.couchbase.com/server/current/rest-api/rest-buckets-summary.html
- https://github.com/projectdiscovery/nuclei-templates/issues/12764
