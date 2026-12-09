---
title: 'square-access: Square Access Token'
cve: ''
severity: 高危
type: ''
vendor: ''
product: square access
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/tokens/square/square-access.yaml
biupoc_url: https://poc.biu.life/ti/0mDAC4mfQplS4N27rkoxbB5MX7kosajMo9FbPmi0iATvA1q2loBPN0WN_OhUAilM4pBT
references:
- https://developer.squareup.com/docs/build-basics/access-tokens
- https://developer.squareup.com/docs/auth
- https://support.emailmeform.com/en/articles/13193074-how-to-get-your-square-access-token-and-location-id
- https://developer.squareup.com/reference/square/o-auth-api/obtain-token
- https://developer.squareup.com/docs/oauth-api/overview
- https://developer.squareup.com/reference/square/o-auth-api/renew-token
- https://developer.squareup.com/reference/square/o-auth-api/retrieve-token-status
- https://developer.squareup.com/docs/oauth-api/receive-and-manage-tokens
---

# square-access: Square Access Token

> 数据来源：[BiuPoC](https://poc.biu.life/ti/0mDAC4mfQplS4N27rkoxbB5MX7kosajMo9FbPmi0iATvA1q2loBPN0WN_OhUAilM4pBT) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：square access
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

No description available.

## PoC

```yaml
id: square-access

info:
  name: Square Access Token
  author: DhiyaneshDK
  severity: high
  reference:
    - https://developer.squareup.com/docs/build-basics/access-tokens
    - https://github.com/praetorian-inc/noseyparker/blob/main/crates/noseyparker/data/default/builtin/rules/square.yml
    - https://github.com/semgrep/semgrep-rules/blob/develop/generic/secrets/gitleaks/square-access-token.yaml
  metadata:
    verified: true
    max-request: 1
  tags: square,token,exposure,vuln,third-party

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
          - 'EAAAl[^\s]+'
        internal: true

  - raw:
      - |
        @Host: https://connect.squareup.com:443
        GET /v2/locations HTTP/1.1
        Host: connect.squareup.com
        Square-Version: 2023-01-19
        Authorization: Bearer {{token}}
        Content-Type: application/json

    disable-path-automerge: true
    matchers:
      - type: word
        part: body
        words:
          - 'locations'
          - 'longitude'
          - 'country'
        condition: and

    extractors:
      - type: dsl
        dsl:
          - token
# digest: 4a0a00473045022100975eb1eeb4e3e5abe061f4954f63db5481d0fee9e79631441cf3ccdd88d91a7a0220614a79af4b8119752b9953c2f1d68535485c748a9bd5ed3eca6f3d071aa188f0:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_square-access-square-access-token.yaml`](../../pocs/2025/2025_square-access-square-access-token.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/tokens/square/square-access.yaml
- https://developer.squareup.com/docs/build-basics/access-tokens
- https://developer.squareup.com/docs/auth
- https://support.emailmeform.com/en/articles/13193074-how-to-get-your-square-access-token-and-location-id
- https://developer.squareup.com/reference/square/o-auth-api/obtain-token
- https://developer.squareup.com/docs/oauth-api/overview
- https://developer.squareup.com/reference/square/o-auth-api/renew-token
- https://developer.squareup.com/reference/square/o-auth-api/retrieve-token-status
- https://developer.squareup.com/docs/oauth-api/receive-and-manage-tokens
