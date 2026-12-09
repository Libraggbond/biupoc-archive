---
title: 'square-oauth-secret: Square OAuth Secret'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Square OAuth Secret
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/file/keys/square-oauth-secret.yaml
biupoc_url: https://poc.biu.life/ti/xWmjnXhl28vdw7epTI0y0xQ4AAyHA19hHiXkuQdPQXwC6t-OhKsxO3Ivn2ZyChzmfjFWOBChA-U
references:
- https://developer.squareup.com/docs/oauth-api/overview
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/secrets-policies/secrets-policy-index/git-secrets-16
- https://help.keragon.com/hc/en-us/articles/18570790814738-How-to-find-your-OAuth-2-0-client-credentials-in-Square
- https://developer.squareup.com/reference/square/o-auth-api/obtain-token
- https://developer.squareup.com/docs/oauth-api/best-practices
- https://docs.arcade.dev/en/references/auth-providers/square
- https://semgrep.dev/r?q=generic.secrets.security.detected-square-oauth-secret.detected-square-oauth-secret
- https://developer.squareup.com/docs/build-basics/access-tokens
- https://github.com/wheniwork/oauth2-square
- https://s4e.io/tools/square-oauth-secret-token-detection-scanner
---

# square-oauth-secret: Square OAuth Secret

> 数据来源：[BiuPoC](https://poc.biu.life/ti/xWmjnXhl28vdw7epTI0y0xQ4AAyHA19hHiXkuQdPQXwC6t-OhKsxO3Ivn2ZyChzmfjFWOBChA-U) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Square OAuth Secret
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

No description available.

## PoC

```yaml
id: square-oauth-secret

info:
  name: Square OAuth Secret
  author: gaurang
  severity: high
  tags: file,keys,token,square
file:
  - extensions:
      - all

    extractors:
      - type: regex
        regex:
          - "sq0csp-[0-9A-Za-z\\-_]{43}"
# digest: 4b0a004830460221009eff13e060e78b8fbea27a25b87a6ce193f02391744250bc3e1a94f545768270022100f8fe5bad1dace677be60726344a801d7da74572c548c70220229e2dda0741ea8:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_square-oauth-secret-square-oauth-secret.yaml`](../../pocs/2025/2025_square-oauth-secret-square-oauth-secret.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/file/keys/square-oauth-secret.yaml
- https://developer.squareup.com/docs/oauth-api/overview
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/secrets-policies/secrets-policy-index/git-secrets-16
- https://help.keragon.com/hc/en-us/articles/18570790814738-How-to-find-your-OAuth-2-0-client-credentials-in-Square
- https://developer.squareup.com/reference/square/o-auth-api/obtain-token
- https://developer.squareup.com/docs/oauth-api/best-practices
- https://docs.arcade.dev/en/references/auth-providers/square
- https://semgrep.dev/r?q=generic.secrets.security.detected-square-oauth-secret.detected-square-oauth-secret
- https://developer.squareup.com/docs/build-basics/access-tokens
- https://github.com/wheniwork/oauth2-square
- https://s4e.io/tools/square-oauth-secret-token-detection-scanner
