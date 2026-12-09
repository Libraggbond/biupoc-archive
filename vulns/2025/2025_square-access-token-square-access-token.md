---
title: 'square-access-token: Square Access Token'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Square Access Token
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/file/keys/square-access-token.yaml
biupoc_url: https://poc.biu.life/ti/sXtYVSvoi21bUheqJyqTMg3u8-G8XUNEZgEbuNvBtTyGTQw80NzDXXigaAhquDGdbLEFYvjvFA
references:
- https://developer.squareup.com/docs/build-basics/access-tokens
- https://support.emailmeform.com/en/articles/13193074-how-to-get-your-square-access-token-and-location-id
- https://developer.squareup.com/docs/build-basics/general-considerations/using-rest-api
- https://developer.squareup.com/docs/auth
- https://developer.squareup.com/reference/square/o-auth-api/obtain-token
- https://docs.gitguardian.com/secrets-detection/secrets-detection-engine/detectors/specifics/square_token
- https://developer.squareup.com/docs/oauth-api/best-practices
- https://developer.squareup.com/reference/square/o-auth-api/retrieve-token-status
---

# square-access-token: Square Access Token

> 数据来源：[BiuPoC](https://poc.biu.life/ti/sXtYVSvoi21bUheqJyqTMg3u8-G8XUNEZgEbuNvBtTyGTQw80NzDXXigaAhquDGdbLEFYvjvFA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Square Access Token
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

No description available.

## PoC

```yaml
id: square-access-token

info:
  name: Square Access Token
  author: gaurang,daffainfo
  severity: high
  tags: file,keys,token,square
file:
  - extensions:
      - all

    extractors:
      - type: regex
        regex:
          - "EAAAE[a-zA-Z0-9_-]{59}"
          - "sq0atp-[0-9A-Za-z\\-_]{22}"
# digest: 490a0046304402205eb80b7cea2ccbc34e5f6e5dcfaec596ebd416733858b0321c9cf97eb8853a310220764f504034be56b360cb6eca012e48eaf27994b335c65c9180f96d1c02073862:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_square-access-token-square-access-token.yaml`](../../pocs/2025/2025_square-access-token-square-access-token.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/file/keys/square-access-token.yaml
- https://developer.squareup.com/docs/build-basics/access-tokens
- https://support.emailmeform.com/en/articles/13193074-how-to-get-your-square-access-token-and-location-id
- https://developer.squareup.com/docs/build-basics/general-considerations/using-rest-api
- https://developer.squareup.com/docs/auth
- https://developer.squareup.com/reference/square/o-auth-api/obtain-token
- https://docs.gitguardian.com/secrets-detection/secrets-detection-engine/detectors/specifics/square_token
- https://developer.squareup.com/docs/oauth-api/best-practices
- https://developer.squareup.com/reference/square/o-auth-api/retrieve-token-status
