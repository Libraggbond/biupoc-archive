---
title: 'rqlite-unauth: rqlite - Unauthenticated HTTP API Access'
cve: ''
severity: 高危
type: ''
vendor: rqlite
product: rqlite
published: '2026-12-08'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/rqlite-unauth.yaml
biupoc_url: https://poc.biu.life/ti/VuzvLNAnufgWsHhTFZacmMJfvqCzJQ2NVLv_AdOojTI2a2lz9y9BghZJ4xbQHsYTNdeJG1zAntTsDFaSuZR0DXHhgEWIZ3P-
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/rqlite-unauth.yaml
---

# rqlite-unauth: rqlite - Unauthenticated HTTP API Access

> 数据来源：[BiuPoC](https://poc.biu.life/ti/VuzvLNAnufgWsHhTFZacmMJfvqCzJQ2NVLv_AdOojTI2a2lz9y9BghZJ4xbQHsYTNdeJG1zAntTsDFaSuZR0DXHhgEWIZ3P-) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：rqlite
- **收录日期**：2026-12-08
- **PoC 状态**：Public

## 描述

rqlite, a distributed relational database built on SQLite, exposes its HTTP API without authentication unless it is started with an authentication file (-auth). An unauthenticated node lets anyone read cluster and node status, and run arbitrary SQL queries and statements through the /db/query and /db/execute endpoints.

## PoC

```yaml
id: rqlite-unauth

info:
  name: rqlite - Unauthenticated HTTP API Access
  author: franco944796
  severity: high
  description: |
    rqlite, a distributed relational database built on SQLite, exposes its HTTP API without authentication unless it is started with an authentication file (-auth). An unauthenticated node lets anyone read cluster and node status, and run arbitrary SQL queries and statements through the /db/query and /db/execute endpoints.
  remediation: |
    Start rqlited with -auth and a credentials file that grants only the required permissions, enable TLS, and restrict network access to the HTTP API port.
  reference:
    - https://rqlite.io/docs/guides/security/
    - https://github.com/rqlite/rqlite
  classification:
    cwe-id: CWE-306
  metadata:
    verified: true
    max-request: 1
    vendor: rqlite
    product: rqlite
  tags: rqlite,sqlite,database,exposure,misconfig,unauth

http:
  - method: GET
    path:
      - "{{BaseURL}}/status"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - '"build":'
          - '"store":'
          - '"http":'
        condition: and

      - type: word
        part: header
        words:
          - 'X-Rqlite-Version'
        case-insensitive: true

      - type: status
        status:
          - 200

    extractors:
      - type: kval
        kval:
          - x_rqlite_version
# digest: 4a0a00473045022057721c9a42988b52b48cd3a97ee0f46e480fc9c0d4748d5848751e85bcba6ba9022100b7558b81608c224ad812fba18b11be6dcfd94c82e008d3f9fdb625e45d4fdf06:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_rqlite-unauth-rqlite-unauthenticated-http-api-access.yaml`](../../pocs/2026/2026_rqlite-unauth-rqlite-unauthenticated-http-api-access.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/rqlite-unauth.yaml
