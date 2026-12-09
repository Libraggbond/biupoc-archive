---
title: 'pgwatch2-db-exposure: Pgwatch2 DBs to monitor - Exposure'
cve: ''
severity: 高危
type: ''
vendor: ''
product: pgwatch2
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/pgwatch2-db-exposure.yaml
biupoc_url: https://poc.biu.life/ti/1S3TLi5-PJ5_8rSD4BWI6QpHYI-F6YYIeLem1ouAFhAusCx5LGoR4mntAXXdA1sBXYdLskanCwIpUwf7PNSLYUF1J9u7Ww
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.4
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/other/pgwatch2-db-exposure.yaml
- https://pgwatch2.readthedocs.io/en/latest/preparing_databases.html
- https://github.com/cybertec-postgresql/pgwatch2
---

# pgwatch2-db-exposure: Pgwatch2 DBs to monitor - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/1S3TLi5-PJ5_8rSD4BWI6QpHYI-F6YYIeLem1ouAFhAusCx5LGoR4mntAXXdA1sBXYdLskanCwIpUwf7PNSLYUF1J9u7Ww) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：pgwatch2
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Pgwatch2 :: DBs to monitor Dashboard was discovered.

## PoC

```yaml
id: pgwatch2-db-exposure

info:
  name: Pgwatch2 DBs to monitor - Exposure
  author: DhiyaneshDK
  severity: high
  description: |
    Pgwatch2 :: DBs to monitor Dashboard was discovered.
  metadata:
    verified: true
    max-request: 1
    shodan-query: title:"Pgwatch2"
  tags: dashboard,exposure,pgwatch2,unauth,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    host-redirects: true
    max-redirects: 2

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "Databases under monitoring"
          - "pgwatch2"
        condition: and

      - type: status
        status:
          - 200
# digest: 4a0a00473045022045260e0de3062bf8f3ea631a6cecb512a9c2276fdd9632e5d04f817f10329d440221009cbe5bc9f1b3c62019421f3d39bc2e13d4b8f7392d7698a2ac4f7de6b07e14ab:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_pgwatch2-db-exposure-pgwatch2-dbs-to-monitor-exposure.yaml`](../../pocs/2025/2025_pgwatch2-db-exposure-pgwatch2-dbs-to-monitor-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/pgwatch2-db-exposure.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.4
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/other/pgwatch2-db-exposure.yaml
- https://pgwatch2.readthedocs.io/en/latest/preparing_databases.html
- https://github.com/cybertec-postgresql/pgwatch2
