---
title: 'stackhawk-api: StackHawk API Key'
cve: ''
severity: 高危
type: ''
vendor: ''
product: stackhawk-api
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/tokens/stackhawk/stackhawk-api.yaml
biupoc_url: https://poc.biu.life/ti/ajkbHccKcxXOvkXAF_n22BWP4r_TlavHOmak0rUhuJfZ56r3vRQuxnPrCMs-6gLmT7yKrA
references:
- https://docs.stackhawk.com/apidocs/
- https://app.stackhawk.com/settings/apikeys
- https://docs.stackhawk.com/hawkscan/running-hawkscan/
- https://github.com/marketplace/actions/stackhawk-hawkscan-action
- https://docs.stackhawk.com/platform/service-keys/
- https://help.stackhawk.com/en/articles/6194713-authenticating-hawkscan-to-applications-using-an-api-key
- https://www.stackhawk.com/
---

# stackhawk-api: StackHawk API Key

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ajkbHccKcxXOvkXAF_n22BWP4r_TlavHOmak0rUhuJfZ56r3vRQuxnPrCMs-6gLmT7yKrA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：stackhawk-api
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

No description available.

## PoC

```yaml
id: stackhawk-api

info:
  name: StackHawk API Key
  author: DhiyaneshDK
  severity: high
  reference:
    - https://github.com/praetorian-inc/noseyparker/blob/main/crates/noseyparker/data/default/builtin/rules/stackhawk.yml
    - https://apidocs.stackhawk.com/reference/login
    - https://docs.stackhawk.com/web-app/
  metadata:
    verified: true
    max-request: 1
  tags: stackhawk,token,exposure,vuln,third-party

flow: http(1) && http(2)

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    matchers:
      - type: regex
        part: body
        name: token
        regex:
          - '\b(hawk\.[0-9A-Za-z_-]{20}\.[0-9A-Za-z_-]{20})\b'
        internal: true

  - raw:
      - |
        @Host: https://api.stackhawk.com:443
        GET /api/v1/auth/login HTTP/1.1
        Host: api.stackhawk.com
        X-ApiKey: {{token}}
        Accept: application/json

    disable-path-automerge: true
    matchers:
      - type: dsl
        dsl:
          - 'status_code == 200'
          - 'contains(body, "token")'
          - 'contains(content_type, "application/json")'
        condition: and

    extractors:
      - type: dsl
        dsl:
          - token
# digest: 4a0a0047304502200e92b77733fe03ca9b026dd976665b4780479796745ecb328e4dc72aa5c18cea02210081e95382b7bfa05c34b5f309f46e6ed981c887d181a8313cf9e1b3aa2ce567f1:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_stackhawk-api-stackhawk-api-key.yaml`](../../pocs/2025/2025_stackhawk-api-stackhawk-api-key.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/tokens/stackhawk/stackhawk-api.yaml
- https://docs.stackhawk.com/apidocs/
- https://app.stackhawk.com/settings/apikeys
- https://docs.stackhawk.com/hawkscan/running-hawkscan/
- https://github.com/marketplace/actions/stackhawk-hawkscan-action
- https://docs.stackhawk.com/platform/service-keys/
- https://help.stackhawk.com/en/articles/6194713-authenticating-hawkscan-to-applications-using-an-api-key
- https://www.stackhawk.com/
