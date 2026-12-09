---
title: 'shoppable-token: Shoppable Service Auth Token'
cve: ''
severity: ''
type: ''
vendor: ''
product: shoppable
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/tokens/generic/shoppable-token.yaml
biupoc_url: https://poc.biu.life/ti/sJ3lbuValbLWYGYl2_aukWeEZtHkukYmeBhYNKix2WGxo9u0p56moRm_k7oY28VNU0KSHkOWeD2jHCyF
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v8.3.5
- https://github.com/projectdiscovery/nuclei-templates/blob/main/exposures/tokens/generic/shoppable-token.yaml
- https://ask.shoppable.com/knowledge/shoppable-v6-catalog-call-api
- https://ask.shoppable.com/knowledge/shoppable-v5-product-api-call-documentation
- https://gist.github.com/emadshanab/f19b2805edd56116f8c8235d0d246e58
---

# shoppable-token: Shoppable Service Auth Token

> 数据来源：[BiuPoC](https://poc.biu.life/ti/sJ3lbuValbLWYGYl2_aukWeEZtHkukYmeBhYNKix2WGxo9u0p56moRm_k7oY28VNU0KSHkOWeD2jHCyF) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **影响产品**：shoppable
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

No description available.

## PoC

```yaml
id: shoppable-token

info:
  name: Shoppable Service Auth Token
  author: philippedelteil
  severity: unknown
  reference:
    - https://ask.shoppable.com/knowledge/quick-start-api-guide
  metadata:
    max-request: 1
  tags: exposure,shoppable,token,auth,service,generic,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    matchers:
      - type: word
        part: body
        words:
          - data-shoppable-auth-token
# digest: 4b0a00483046022100ed7a423cb837b986a51f519b37a73201ea8d40fbecb6132f6121a74a87941d60022100c1915a0d9087ac393762ffa416f32dd57616eecf57f5c55ce9be9110243f945e:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_shoppable-token-shoppable-service-auth-token.yaml`](../../pocs/2025/2025_shoppable-token-shoppable-service-auth-token.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/tokens/generic/shoppable-token.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v8.3.5
- https://github.com/projectdiscovery/nuclei-templates/blob/main/exposures/tokens/generic/shoppable-token.yaml
- https://ask.shoppable.com/knowledge/shoppable-v6-catalog-call-api
- https://ask.shoppable.com/knowledge/shoppable-v5-product-api-call-documentation
- https://gist.github.com/emadshanab/f19b2805edd56116f8c8235d0d246e58
