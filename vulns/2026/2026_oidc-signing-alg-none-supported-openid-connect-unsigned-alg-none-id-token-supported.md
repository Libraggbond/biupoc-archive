---
title: 'oidc-signing-alg-none-supported: OpenID Connect - Unsigned (alg none) ID Token Supported'
cve: ''
severity: 中危
type: ''
vendor: ''
product: ''
published: '2026-09-23'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/oidc-signing-alg-none-supported.yaml
biupoc_url: https://poc.biu.life/ti/9d7K9UlDaKZpc8zwxu8bcSZrrkftPOVvdls9SYEp5iiYi_OOuaVWONMXFAorfPdSyujNwVkxrPK6L6RbJZM_9I6KtFWt0u1GBNLxAKdgCNN_va6vd6aJSo4dEmT-o-M1vRQf
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/oidc-signing-alg-none-supported.yaml
---

# oidc-signing-alg-none-supported: OpenID Connect - Unsigned (alg none) ID Token Supported

> 数据来源：[BiuPoC](https://poc.biu.life/ti/9d7K9UlDaKZpc8zwxu8bcSZrrkftPOVvdls9SYEp5iiYi_OOuaVWONMXFAorfPdSyujNwVkxrPK6L6RbJZM_9I6KtFWt0u1GBNLxAKdgCNN_va6vd6aJSo4dEmT-o-M1vRQf) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **收录日期**：2026-09-23
- **PoC 状态**：Public

## 描述

The OpenID Connect discovery document advertises "none" among its id_token_signing_alg_values_supported, meaning the authorization server is willing to issue ID tokens with no signature. A relying party that accepts such a token cannot verify its integrity, enabling JWT "alg:none" forgery and authentication bypass. The "none" algorithm should never be offered for ID tokens in production.

## PoC

```yaml
id: oidc-signing-alg-none-supported

info:
  name: OpenID Connect - Unsigned (alg none) ID Token Supported
  author: rocky55ayush
  severity: medium
  description: |
    The OpenID Connect discovery document advertises "none" among its id_token_signing_alg_values_supported, meaning the authorization server is willing to issue ID tokens with no signature. A relying party that accepts such a token cannot verify its integrity, enabling JWT "alg:none" forgery and authentication bypass. The "none" algorithm should never be offered for ID tokens in production.
  reference:
    - https://openid.net/specs/openid-connect-discovery-1_0.html
    - https://datatracker.ietf.org/doc/html/rfc7518#section-3.6
    - https://datatracker.ietf.org/doc/html/draft-ietf-oauth-security-topics
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:H/PR:N/UI:N/S:U/C:N/I:H/A:N
    cvss-score: 5.9
    cwe-id: CWE-347
  metadata:
    max-request: 3
  tags: oidc,openid,oauth,jwt,keycloak,misconfig

http:
  - method: GET
    path:
      - "{{BaseURL}}/.well-known/openid-configuration"
      - "{{BaseURL}}/realms/master/.well-known/openid-configuration"
      - "{{BaseURL}}/auth/realms/master/.well-known/openid-configuration"

    stop-at-first-match: true
    matchers-condition: and
    matchers:
      - type: status
        status:
          - 200

      - type: word
        part: content_type
        words:
          - "application/json"

      - type: word
        part: body
        words:
          - '"id_token_signing_alg_values_supported"'

      - type: regex
        part: body
        regex:
          - '"id_token_signing_alg_values_supported"\s*:\s*\[[^\]]*"none"'

    extractors:
      - type: regex
        part: body
        group: 1
        regex:
          - '"issuer"\s*:\s*"([^"]+)"'
# digest: 4a0a00473045022100d93c16ef9d6a3933b61720ed470bd6bb336e63f3882ac3154a0767ddb0c4b8e702202af1ba7a75c19772db218da2d02c6aa87cf20428f0faddf650bec87140cb6e76:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_oidc-signing-alg-none-supported-openid-connect-unsigned-alg-none-id-token-supported.yaml`](../../pocs/2026/2026_oidc-signing-alg-none-supported-openid-connect-unsigned-alg-none-id-token-supported.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/oidc-signing-alg-none-supported.yaml
