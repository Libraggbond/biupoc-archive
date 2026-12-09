---
title: 'graphiql-exposure: GraphiQL - Exposure'
cve: ''
severity: 低危
type: ''
vendor: ''
product: GraphiQL
published: '2026-03-25'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/graphql/graphiql-exposure.yaml
biupoc_url: https://poc.biu.life/ti/nsZxmJ1YpQH__1Fz3lISioWI39CfsC3H3UdCE7H1qBz5z2tuYBWrcmK5X30hBFcwosu0m2Q
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/graphql/graphiql-exposure.yaml
- https://github.com/projectdiscovery/nuclei-templates/issues/15614
- https://pentest-tools.com/vulnerabilities-exploits/graphiql-exposure_29038
- https://s4e.io/tools/graphiql-console-exposure-detection-scanner
- https://www.acunetix.com/vulnerabilities/web/graphiql-explorer-playground-enabled/
---

# graphiql-exposure: GraphiQL - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/nsZxmJ1YpQH__1Fz3lISioWI39CfsC3H3UdCE7H1qBz5z2tuYBWrcmK5X30hBFcwosu0m2Q) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：GraphiQL
- **收录日期**：2026-03-25
- **PoC 状态**：Public

## 描述

Detected publicly exposed GraphiQL consoles.

## PoC

```yaml
id: graphiql-exposure

info:
  name: GraphiQL - Exposure
  author: Vincent Olagbemide
  severity: low
  description: |
    Detected publicly exposed GraphiQL consoles.
  reference:
    - https://github.com/graphql/graphiql
  metadata:
    verified: true
    max-request: 6
    shodan-query: html:"GraphiQL"
  tags: misconfig,graphql,graphiql,exposure

http:
  - method: GET
    path:
      - "{{BaseURL}}/graphiql"
      - "{{BaseURL}}/graphql"
      - "{{BaseURL}}/api/graphql"
      - "{{BaseURL}}/v1/graphql"
      - "{{BaseURL}}/query"
      - "{{BaseURL}}"

    redirects: true
    max-redirects: 2

    stop-at-first-match: true

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "graphiql.createFetcher"
          - "id=\"graphiql\""
          - "id='graphiql'"
          - "/graphiql.css"
        condition: or

      - type: status
        status:
          - 200
# digest: 4b0a004830460221009497dc906be231b68a9a2cee691663ca9530d128f7c23e25d7cdcb24f8a3898f022100d0c9b26f327fe239a724bce8afad13778c4d73e4c4c8699248d2b6ea57e97d89:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_graphiql-exposure-graphiql-exposure.yaml`](../../pocs/2026/2026_graphiql-exposure-graphiql-exposure.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/graphql/graphiql-exposure.yaml
- https://github.com/projectdiscovery/nuclei-templates/issues/15614
- https://pentest-tools.com/vulnerabilities-exploits/graphiql-exposure_29038
- https://s4e.io/tools/graphiql-console-exposure-detection-scanner
- https://www.acunetix.com/vulnerabilities/web/graphiql-explorer-playground-enabled/
