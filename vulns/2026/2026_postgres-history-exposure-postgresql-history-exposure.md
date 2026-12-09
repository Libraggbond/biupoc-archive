---
title: 'postgres-history-exposure: PostgreSQL History - Exposure'
cve: ''
severity: 低危
type: ''
vendor: postgresql
product: postgres history exposure
published: '2026-01-16'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/postgres-history-exposure.yaml
biupoc_url: https://poc.biu.life/ti/DDVAO8s5SYHA70OY3C5lQqvJ24bL4O-jqocqmG3tENOtXGcPQIdSWz9itzNOG4yknCqMVGhHcy8Fa3ax6xTD9U19
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/postgres-history-exposure.yaml
- https://s4e.io/tools/postgresql-history-exposure-detection-scanner
- https://github.com/projectdiscovery/nuclei-templates/issues/14844
- https://github.com/projectdiscovery/nuclei-templates/releases
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.8
- https://cve.imfht.com/poc_detail/430162546705ac09bd51e444d01a7294721fef08
- https://changes.detectify.com/en/now-testing-for-the-following-vulnerabilities-mS8nZprr
---

# postgres-history-exposure: PostgreSQL History - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/DDVAO8s5SYHA70OY3C5lQqvJ24bL4O-jqocqmG3tENOtXGcPQIdSWz9itzNOG4yknCqMVGhHcy8Fa3ax6xTD9U19) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：postgres history exposure
- **收录日期**：2026-01-16
- **PoC 状态**：Public

## 描述

Exposed PostgreSQL history files (.psql_history) were detected. These files contain a record of executed SQL commands and may disclose sensitive information like passwords, database schemas, and query logic.

## PoC

```yaml
id: postgres-history-exposure

info:
  name: PostgreSQL History - Exposure
  author: theamanrawat,0x_Akoko
  severity: low
  description: |
    Exposed PostgreSQL history files (.psql_history) were detected. These files contain a record of executed SQL commands and may disclose sensitive information like passwords, database schemas, and query logic.
  reference:
    - https://www.postgresql.org/docs/current/app-psql.html#APP-PSQL-FILES
  metadata:
    verified: true
    max-requests: 3
  tags: postgres,exposure,config,history,database,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/.psql_history"
      - "{{BaseURL}}/psql_history"
      - "{{BaseURL}}/.postgresql_history"

    stop-at-first-match: true
    matchers:
      - type: dsl
        dsl:
          - 'status_code == 200'
          - '!contains(content_type, "text/html")'
          - 'contains_all(to_lower(body), "select", "from", "where")'
          - 'contains_any(body, "select * from", "SELECT * FROM", "insert into", "INSERT INTO", "update ", "UPDATE ")'
          - 'regex("(?m)^\\\\(q|h|\\?|g|d|dt|du|l|c|connect|copy)", body)'
        condition: and
# digest: 490a004630440220686a4a0fd9a92b08c40c34d32eba53f2ecc8812007f5f4f2b9308df48a22e5d00220034335c1bf10021eb69be95bc9afa7b36a98f6159fc798566790a797f3dfa467:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_postgres-history-exposure-postgresql-history-exposure.yaml`](../../pocs/2026/2026_postgres-history-exposure-postgresql-history-exposure.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/postgres-history-exposure.yaml
- https://s4e.io/tools/postgresql-history-exposure-detection-scanner
- https://github.com/projectdiscovery/nuclei-templates/issues/14844
- https://github.com/projectdiscovery/nuclei-templates/releases
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.8
- https://cve.imfht.com/poc_detail/430162546705ac09bd51e444d01a7294721fef08
- https://changes.detectify.com/en/now-testing-for-the-following-vulnerabilities-mS8nZprr
