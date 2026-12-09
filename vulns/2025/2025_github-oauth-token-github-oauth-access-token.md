---
title: 'github-oauth-token: Github OAuth Access Token'
cve: ''
severity: 高危
type: ''
vendor: ''
product: github-oauth-token
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/file/keys/github/github-oauth-token.yaml
biupoc_url: https://poc.biu.life/ti/EnFTiWEfTRjc4v_4wkL107SlXnri9_KNTYD16aIpa-CpykJSKQuj2w45NfMF___WcNAkHaujFMHr7S9Yomw
references:
- https://docs.github.com/en/apps/oauth-apps/building-oauth-apps/authorizing-oauth-apps
- https://docs.github.com/en/apps/creating-github-apps/authenticating-with-a-github-app/generating-a-user-access-token-for-a-github-app
- https://docs.github.com/en/rest/authentication/authenticating-to-the-rest-api
- https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens
- https://github.com/settings/tokens
- https://docs.github.com/en/apps/oauth-apps/building-oauth-apps/creating-an-oauth-app
- https://docs.github.com/en/apps/oauth-apps/building-oauth-apps/scopes-for-oauth-apps
- https://docs.gitguardian.com/secrets-detection/secrets-detection-engine/detectors/specifics/github_oauth_token
- https://logto.io/oauth-providers-explorer/github
- https://stackoverflow.com/questions/31159275/how-do-i-generate-the-github-oauth-token-for-organization-accounts
---

# github-oauth-token: Github OAuth Access Token

> 数据来源：[BiuPoC](https://poc.biu.life/ti/EnFTiWEfTRjc4v_4wkL107SlXnri9_KNTYD16aIpa-CpykJSKQuj2w45NfMF___WcNAkHaujFMHr7S9Yomw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：github-oauth-token
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

No description available.

## PoC

```yaml
id: github-oauth-token

info:
  name: Github OAuth Access Token
  author: tanq16
  severity: high
  tags: file,keys,token,github
file:
  - extensions:
      - all

    extractors:
      - type: regex
        regex:
          - "gho_.{36}"
# digest: 4a0a004730450221008a44d0ab712141eb4c3aa18d356c56e47bc1000f98cb537a81d11f69703b7b2302202d07f8be7c00663b3c7b2a0b5bd07bd4b796020b80418004f360eff00f8b8430:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_github-oauth-token-github-oauth-access-token.yaml`](../../pocs/2025/2025_github-oauth-token-github-oauth-access-token.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/file/keys/github/github-oauth-token.yaml
- https://docs.github.com/en/apps/oauth-apps/building-oauth-apps/authorizing-oauth-apps
- https://docs.github.com/en/apps/creating-github-apps/authenticating-with-a-github-app/generating-a-user-access-token-for-a-github-app
- https://docs.github.com/en/rest/authentication/authenticating-to-the-rest-api
- https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens
- https://github.com/settings/tokens
- https://docs.github.com/en/apps/oauth-apps/building-oauth-apps/creating-an-oauth-app
- https://docs.github.com/en/apps/oauth-apps/building-oauth-apps/scopes-for-oauth-apps
- https://docs.gitguardian.com/secrets-detection/secrets-detection-engine/detectors/specifics/github_oauth_token
- https://logto.io/oauth-providers-explorer/github
- https://stackoverflow.com/questions/31159275/how-do-i-generate-the-github-oauth-token-for-organization-accounts
