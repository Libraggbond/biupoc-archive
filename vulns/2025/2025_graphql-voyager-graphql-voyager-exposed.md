---
title: 'graphql-voyager: GraphQL Voyager - Exposed'
cve: ''
severity: 低危
type: ''
vendor: ''
product: GraphQL Voyager
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/graphql/graphql-voyager.yaml
biupoc_url: https://poc.biu.life/ti/6RdJtvua1JlgvpNAOuRoMINORZMNoIt59ijzUPzLpFjqr52kYqE7JEcDEEVLGC5M7Fdc-nn7zJz1L7w
references:
- https://github.com/APIs-guru/graphql-voyager
- https://apis.guru/graphql-voyager/
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.0
- https://infosecwriteups.com/graphql-voyager-as-a-tool-for-security-testing-86d3c634bcd9
- https://github.com/APIs-guru/graphql-voyager/issues
- https://hub.docker.com/r/graphql/voyager
- https://roadie.io/backstage/plugins/graph-ql-voyager/
---

# graphql-voyager: GraphQL Voyager - Exposed

> 数据来源：[BiuPoC](https://poc.biu.life/ti/6RdJtvua1JlgvpNAOuRoMINORZMNoIt59ijzUPzLpFjqr52kYqE7JEcDEEVLGC5M7Fdc-nn7zJz1L7w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：GraphQL Voyager
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

GraphQL Voyager UI exposed (often a dev tool) which visualizes the GraphQL schema in production.

## PoC

```yaml
id: graphql-voyager

info:
  name: GraphQL Voyager - Exposed
  author: Hamza Sahin
  severity: low
  description: |
    GraphQL Voyager UI exposed (often a dev tool) which visualizes the GraphQL schema in production.
  metadata:
    verified: true
    max-request: 4
    shodan-query: html:"voyager.min.js"
  tags: misconfig,graphql,voyager,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/voyager"
      - "{{BaseURL}}/voyager/"
      - "{{BaseURL}}/ui/voyager"
      - "{{BaseURL}}/graphql/voyager"

    stop-at-first-match: true

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "GraphQL Voyager"
          - "Voyager helps represent any GraphQL API"

      - type: regex
        part: body
        regex:
          - "(?i)voyager\\.min\\.js"
          - "(?i)/voyager[-_/]static/"
# digest: 4a0a00473045022100f0de1eb3f52d266de37961e95a6d76883af9307416454286ae62554bc52d15ed02207d03dec9df979e3d84c394673c591bc3796a9cf0be4db1499da9e6d630356738:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_graphql-voyager-graphql-voyager-exposed.yaml`](../../pocs/2025/2025_graphql-voyager-graphql-voyager-exposed.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/graphql/graphql-voyager.yaml
- https://github.com/APIs-guru/graphql-voyager
- https://apis.guru/graphql-voyager/
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.0
- https://infosecwriteups.com/graphql-voyager-as-a-tool-for-security-testing-86d3c634bcd9
- https://github.com/APIs-guru/graphql-voyager/issues
- https://hub.docker.com/r/graphql/voyager
- https://roadie.io/backstage/plugins/graph-ql-voyager/
