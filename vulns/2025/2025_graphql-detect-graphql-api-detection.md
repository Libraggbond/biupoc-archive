---
title: 'graphql-detect: GraphQL API Detection'
cve: ''
severity: 低危
type: ''
vendor: ''
product: graphql detect
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/graphql-detect.yaml
biupoc_url: https://poc.biu.life/ti/DQhNjeN8z11wClMRdtIv_LtM8dIbu1U_5JVU5ExSACCGrznLUqcQHmldlpOI2Q2U-QX3Ntt_bg
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/technologies/graphql-detect.yaml
- https://github.com/projectdiscovery/nuclei-templates
---

# graphql-detect: GraphQL API Detection

> 数据来源：[BiuPoC](https://poc.biu.life/ti/DQhNjeN8z11wClMRdtIv_LtM8dIbu1U_5JVU5ExSACCGrznLUqcQHmldlpOI2Q2U-QX3Ntt_bg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：graphql detect
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

GraphQL API was detected.fofa: product="GraphQL"

## PoC

```yaml
id: graphql-detect

info:
  name: GraphQL API Detection
  author: nkxxkn,elsfa7110,ofjaaah,exceed
  severity: info
  verified: true
  description: |-
    GraphQL API was detected.
    fofa: product="GraphQL"
  tags: tech,graphql
  created: 2023/06/14

rules:
  r0:
    request:
      method: POST
      path: /HyperGraphQL
      headers:
        Content-Type: application/json
      body: '{"query":"query IntrospectionQuery{__schema {queryType { name }}}"}'
    expression: response.status == 200 && response.headers['content-type'].contains('application/json') && (response.body.bcontains(b'__schema') || "(Introspection|INTROSPECTION|introspection).*?".bmatches(response.body) || ".*?operation not found.*?".bmatches(response.body))
  r1:
    request:
      method: POST
      path: /___graphql
      headers:
        Content-Type: application/json
      body: '{"query":"query IntrospectionQuery{__schema {queryType { name }}}"}'
    expression: response.status == 200 && response.headers['content-type'].contains('application/json') && (response.body.bcontains(b'__schema') || "(Introspection|INTROSPECTION|introspection).*?".bmatches(response.body) || ".*?operation not found.*?".bmatches(response.body))
  r2:
    request:
      method: POST
      path: /altair
      headers:
        Content-Type: application/json
      body: '{"query":"query IntrospectionQuery{__schema {queryType { name }}}"}'
    expression: response.status == 200 && response.headers['content-type'].contains('application/json') && (response.body.bcontains(b'__schema') || "(Introspection|INTROSPECTION|introspection).*?".bmatches(response.body) || ".*?operation not found.*?".bmatches(response.body))
  r3:
    request:
      method: POST
      path: /api/cask/graphql-playground
      headers:
        Content-Type: application/json
      body: '{"query":"query IntrospectionQuery{__schema {queryType { name }}}"}'
    expression: response.status == 200 && response.headers['content-type'].contains('application/json') && (response.body.bcontains(b'__schema') || "(Introspection|INTROSPECTION|introspection).*?".bmatches(response.body) || ".*?operation not found.*?".bmatches(response.body))
  r4:
    request:
      method: POST
      path: /api/graphql
      headers:
        Content-Type: application/json
      body: '{"query":"query IntrospectionQuery{__schema {queryType { name }}}"}'
    expression: response.status == 200 && response.headers['content-type'].contains('application/json') && (response.body.bcontains(b'__schema') || "(Introspection|INTROSPECTION|introspection).*?".bmatches(response.body) || ".*?operation not found.*?".bmatches(response.body))
  r5:
    request:
      method: POST
      path: /api/graphql/v1
      headers:
        Content-Type: application/json
      body: '{"query":"query IntrospectionQuery{__schema {queryType { name }}}"}'
    expression: response.status == 200 && response.headers['content-type'].contains('application/json') && (response.body.bcontains(b'__schema') || "(Introspection|INTROSPECTION|introspection).*?".bmatches(response.body) || ".*?operation not found.*?".bmatches(response.body))
  r6:
    request:
      method: POST
      path: /explorer
      headers:
        Content-Type: application/json
      body: '{"query":"query IntrospectionQuery{__schema {queryType { name }}}"}'
    expression: response.status == 200 && response.headers['content-type'].contains('application/json') && (response.body.bcontains(b'__schema') || "(Introspection|INTROSPECTION|introspection).*?".bmatches(response.body) || ".*?operation not found.*?".bmatches(response.body))
  r7:
    request:
      method: POST
      path: /express-graphql
      headers:
        Content-Type: application/json
      body: '{"query":"query IntrospectionQuery{__schema {queryType { name }}}"}'
    expression: response.status == 200 && response.headers['content-type'].contains('application/json') && (response.body.bcontains(b'__schema') || "(Introspection|INTROSPECTION|introspection).*?".bmatches(response.body) || ".*?operation not found.*?".bmatches(response.body))
  r8:
    request:
      method: POST
      path: /gql
      headers:
        Content-Type: application/json
      body: '{"query":"query IntrospectionQuery{__schema {queryType { name }}}"}'
    expression: response.status == 200 && response.headers['content-type'].contains('application/json') && (response.body.bcontains(b'__schema') || "(Introspection|INTROSPECTION|introspection).*?".bmatches(response.body) || ".*?operation not found.*?".bmatches(response.body))
  r9:
    request:
      method: POST
      path: /graph
      headers:
        Content-Type: application/json
      body: '{"query":"query IntrospectionQuery{__schema {queryType { name }}}"}'
    expression: response.status == 200 && response.headers['content-type'].contains('application/json') && (response.body.bcontains(b'__schema') || "(Introspection|INTROSPECTION|introspection).*?".bmatches(response.body) || ".*?operation not found.*?".bmatches(response.body))
  r10:
    request:
      method: POST
      path: /graph_cms
      headers:
        Content-Type: application/json
      body: '{"query":"query IntrospectionQuery{__schema {queryType { name }}}"}'
    expression: response.status == 200 && response.headers['content-type'].contains('application/json') && (response.body.bcontains(b'__schema') || "(Introspection|INTROSPECTION|introspection).*?".bmatches(response.body) || ".*?operation not found.*?".bmatches(response.body))
  r11:
    request:
      method: POST
      path: /graphiql
      headers:
        Content-Type: application/json
      body: '{"query":"query IntrospectionQuery{__schema {queryType { name }}}"}'
    expression: response.status == 200 && response.headers['content-type'].contains('application/json') && (response.body.bcontains(b'__schema') || "(Introspection|INTROSPECTION|introspection).*?".bmatches(response.body) || ".*?operation not found.*?".bmatches(response.body))
  r12:
    request:
      method: POST
      path: /graphql
      headers:
        Content-Type: application/json
      body: '{"query":"query IntrospectionQuery{__schema {queryType { name }}}"}'
    expression: response.status == 200 && response.headers['content-type'].contains('application/json') && (response.body.bcontains(b'__schema') || "(Introspection|INTROSPECTION|introspection).*?".bmatches(response.body) || ".*?operation not found.*?".bmatches(response.body))
expression: r0() || r1() || r2() || r3() || r4() || r5() || r6() || r7() || r8() || r9() || r10() || r11() || r12()
```

独立文件：[`pocs/2025/2025_graphql-detect-graphql-api-detection.yaml`](../../pocs/2025/2025_graphql-detect-graphql-api-detection.yaml)


## 参考链接

- 来源：https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/graphql-detect.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/technologies/graphql-detect.yaml
- https://github.com/projectdiscovery/nuclei-templates
