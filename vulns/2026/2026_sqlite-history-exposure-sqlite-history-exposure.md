---
title: 'sqlite-history-exposure: SQLite History - Exposure'
cve: ''
severity: 中危
type: ''
vendor: ''
product: SQLite History
published: '2026-01-24'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/sqlite-history-exposure.yaml
biupoc_url: https://poc.biu.life/ti/ERtvWDpwE-cvVIR97XTFy1xmgnSTmH7XLYjCxw4IXj1rkmDThH3NdLPfzvcW-uKtD1lMZa2eZiuFkntmoOoe
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/sqlite-history-exposure.yaml
- https://pentest-tools.com/vulnerabilities-exploits/sqlite-history-exposure_28679
- https://s4e.io/tools/sqlite-history-file-exposure-scanner
- https://cve.imfht.com/poc_detail/f4306c8572206f0f818dd70395fbc932e2794acc
---

# sqlite-history-exposure: SQLite History - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ERtvWDpwE-cvVIR97XTFy1xmgnSTmH7XLYjCxw4IXj1rkmDThH3NdLPfzvcW-uKtD1lMZa2eZiuFkntmoOoe) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：SQLite History
- **收录日期**：2026-01-24
- **PoC 状态**：Public

## 描述

Detects exposed .sqlite_history files. These files contain SQLite command history, including executed queries, table names, and potentially sensitive data that was queried or inserted.

## PoC

```yaml
id: sqlite-history-exposure

info:
  name: SQLite History - Exposure
  author: theamanrawat
  severity: medium
  description: |
    Detects exposed .sqlite_history files. These files contain SQLite command history, including executed queries, table names, and potentially sensitive data that was queried or inserted.
  impact: |
    Exposed SQLite history can reveal database schema, table structures, sensitive SQL queries (with credentials or tokens), and business logic.
  metadata:
    verified: true
    max-request: 1
    shodan-query: http.html:"CREATE TABLE" http.html:"SELECT"
    fofa-query: body=".schema" && body="SELECT"
    google-dork: intitle:"index of" ".sqlite_history"
  tags: exposure,sqlite,history,database,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/.sqlite_history"

    matchers-condition: and
    matchers:
      - type: dsl
        dsl:
          - 'contains_any(to_lower(body), "select", "insert", "create table", "update", "delete from", ".tables", ".schema",".databases")'
          - 'status_code == 200'
        condition: and

      - type: regex
        part: body
        regex:
          - '(?i)(select|insert|update|delete|create|alter|drop|\.quit|\.schema|\.tables).*[\r\n]+(select|insert|update|delete|create|alter|drop|\.quit|\.schema|\.tables)'

      - type: word
        part: body
        words:
          - "<html"
          - "<!DOCTYPE"
          - "<head"
          - "<body"
          - '{"'
          - '"error"'
          - '"message"'
        negative: true
# digest: 490a0046304402201e1583a24fb7e07bdbc50a75de85e21dccc50d249bafdacd12efe3bb393e196202206440b6f15258d16f29cf709a1694172b1b055a3ea808ebea044a08036c9eba74:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_sqlite-history-exposure-sqlite-history-exposure.yaml`](../../pocs/2026/2026_sqlite-history-exposure-sqlite-history-exposure.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/files/sqlite-history-exposure.yaml
- https://pentest-tools.com/vulnerabilities-exploits/sqlite-history-exposure_28679
- https://s4e.io/tools/sqlite-history-file-exposure-scanner
- https://cve.imfht.com/poc_detail/f4306c8572206f0f818dd70395fbc932e2794acc
