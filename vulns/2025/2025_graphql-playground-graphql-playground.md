---
title: 'graphql-playground: GraphQL Playground'
cve: ''
severity: ''
type: ''
vendor: graphql
product: GraphQL Playground
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/graphql/graphql-playground.yaml
biupoc_url: https://poc.biu.life/ti/fFc2_I0cqQV5XyggMYz2PmTtU-3OR09hFMXbTxoq-_A0uV7qMqvDLVYNFgV8bz_rhxCtWQ
references:
- https://github.com/graphql/graphql-playground
- https://www.apollographql.com/docs/apollo-server/v2/testing/graphql-playground
- https://graphql.org/blog/2020-04-03-graphiql-graphql-playground/
- https://hygraph.com/graphql-playground
- https://www.contentful.com/marketplace/graphql-playground/
- https://docs.opencti.io/latest/development/api-usage/
- https://gql-playground.bigcommerce.com/
- https://developers.thoughtspot.com/docs/graphql-playground
- https://developer.tenable.com/docs/ot-graphiql-playground
---

# graphql-playground: GraphQL Playground

> 数据来源：[BiuPoC](https://poc.biu.life/ti/fFc2_I0cqQV5XyggMYz2PmTtU-3OR09hFMXbTxoq-_A0uV7qMqvDLVYNFgV8bz_rhxCtWQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **影响产品**：GraphQL Playground
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

No description available.

## PoC

```yaml
id: graphql-playground

info:
  name: GraphQL Playground
  author: DhiyaneshDk
  severity: unknown
  reference:
    - https://github.com/graphql/graphql-playground
  classification:
    cpe: cpe:2.3:a:graphql:playground:*:*:*:*:node.js:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: graphql
    product: playground
    shodan-query: title:"GraphQL Playground"
  tags: misconfig,graphql,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - '<title>GraphQL playground</title>'

      - type: word
        part: header
        words:
          - text/html

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100d82950a859ca8847bddf45a76f6550a340a4ec037e44e996d1ee32ef1c427308022014a59b7957bc312677630bba2589b73499072f582cf8d026e554f61b5e96c818:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_graphql-playground-graphql-playground.yaml`](../../pocs/2025/2025_graphql-playground-graphql-playground.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/graphql/graphql-playground.yaml
- https://github.com/graphql/graphql-playground
- https://www.apollographql.com/docs/apollo-server/v2/testing/graphql-playground
- https://graphql.org/blog/2020-04-03-graphiql-graphql-playground/
- https://hygraph.com/graphql-playground
- https://www.contentful.com/marketplace/graphql-playground/
- https://docs.opencti.io/latest/development/api-usage/
- https://gql-playground.bigcommerce.com/
- https://developers.thoughtspot.com/docs/graphql-playground
- https://developer.tenable.com/docs/ot-graphiql-playground
