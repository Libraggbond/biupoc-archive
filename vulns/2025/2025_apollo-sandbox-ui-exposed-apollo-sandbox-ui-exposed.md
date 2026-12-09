---
title: 'apollo-sandbox-ui-exposed: Apollo Sandbox UI - Exposed'
cve: ''
severity: 低危
type: ''
vendor: ''
product: Apollo Sandbox UI
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/graphql/graphql-apollo-sandbox.yaml
biupoc_url: https://poc.biu.life/ti/7RTZYIluQEoR5Mu4IVo2yLGySPzl-etmwL57EzvdfOzUhN9qiVm9Q63jekZKZSwZyq46J-fDV3VnwoWtcJC5pHy5
references:
- https://s4e.io/tools/apollo-sandbox-ui-exposed-detection-scanner
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/graphql/graphql-apollo-sandbox.yaml
- https://www.apollographql.com/docs/graphos/platform/sandbox
- https://github.com/apollographql/embeddable-explorer/security/advisories/GHSA-w87v-7w53-wwxv
- https://cve.imfht.com/poc_detail/eec6d31b3fb063f6bbcd71edd05d86b9336808ce
- https://studio.apollographql.com/sandbox/explorer
- https://www.npmjs.com/package/@apollo/sandbox
- https://cloudjourney.medium.com/apollo-graphql-sandbox-d368b37e7ff1
- https://blog.logrocket.com/intro-apollo-server-3-apollo-sandbox/
---

# apollo-sandbox-ui-exposed: Apollo Sandbox UI - Exposed

> 数据来源：[BiuPoC](https://poc.biu.life/ti/7RTZYIluQEoR5Mu4IVo2yLGySPzl-etmwL57EzvdfOzUhN9qiVm9Q63jekZKZSwZyq46J-fDV3VnwoWtcJC5pHy5) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Apollo Sandbox UI
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Detects the Apollo Sandbox developer interface exposed in production environments, which could facilitate schema discovery or testing by unauthorized users.

## PoC

```yaml
id: apollo-sandbox-ui-exposed

info:
  name: Apollo Sandbox UI - Exposed
  author: Hamza Sahin
  severity: low
  description: |
    Detects the Apollo Sandbox developer interface exposed in production environments, which could facilitate schema discovery or testing by unauthorized users.
  reference:
    - https://www.apollographql.com/docs/studio/sandbox/
  metadata:
    verified: true
    max-request: 1
    shodan-query: http.html:"Apollo Sandbox"
  tags: apollo,misconfig,exposure,graphql,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/"
    headers:
      Accept: text/html

    matchers:
      - type: dsl
        dsl:
          - 'status_code == 200'
          - 'contains_any(body, "<title>Apollo Server", "<title>Apollo Router")'
          - 'contains_any(body, "Apollo Sandbox", "apollo.dev")'
        condition: and
# digest: 4a0a004730450220269337ee3a46c965037b63c9e9e09a3c0ba09af447e0bd4354685c37c8bf5a7b022100843f08e213e56962596b90846e4907d5df14c0c92b31a53e6556a9ee04dfae82:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_apollo-sandbox-ui-exposed-apollo-sandbox-ui-exposed.yaml`](../../pocs/2025/2025_apollo-sandbox-ui-exposed-apollo-sandbox-ui-exposed.yaml)


## 参考链接

- https://s4e.io/tools/apollo-sandbox-ui-exposed-detection-scanner
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/graphql/graphql-apollo-sandbox.yaml
- https://www.apollographql.com/docs/graphos/platform/sandbox
- https://github.com/apollographql/embeddable-explorer/security/advisories/GHSA-w87v-7w53-wwxv
- https://cve.imfht.com/poc_detail/eec6d31b3fb063f6bbcd71edd05d86b9336808ce
- https://studio.apollographql.com/sandbox/explorer
- https://www.npmjs.com/package/@apollo/sandbox
- https://cloudjourney.medium.com/apollo-graphql-sandbox-d368b37e7ff1
- https://blog.logrocket.com/intro-apollo-server-3-apollo-sandbox/
