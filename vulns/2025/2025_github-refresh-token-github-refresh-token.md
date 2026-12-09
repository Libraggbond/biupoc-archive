---
title: 'github-refresh-token: Github Refresh Token'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Github Refresh Token
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/file/keys/github/github-refresh-token.yaml
biupoc_url: https://poc.biu.life/ti/GLXpBftBoaagVSHIppCB4LSGNuYYU6W1kTduR4ydvtV_F6iuv1gkQuhHy2WSFru_N3XVfUDXL7s
references:
- https://docs.github.com/en/apps/creating-github-apps/authenticating-with-a-github-app/refreshing-user-access-tokens
- https://github.com/cvega/githubapp-token-refresh
- https://docs.github.com/en/apps/creating-github-apps/authenticating-with-a-github-app/generating-a-user-access-token-for-a-github-app
- https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/token-expiration-and-revocation
- https://github.com/nextauthjs/next-auth/discussions/4416
- https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens
- https://www.reddit.com/r/Supabase/comments/1l5j57n/refresh_github_access_token/
- https://medium.com/@evaGachirwa/how-to-update-github-access-after-the-expiration-of-the-personal-access-token-c02ff4ff7369
- https://stackoverflow.com/questions/70283510/how-to-update-a-github-access-token-via-command-line
---

# github-refresh-token: Github Refresh Token

> 数据来源：[BiuPoC](https://poc.biu.life/ti/GLXpBftBoaagVSHIppCB4LSGNuYYU6W1kTduR4ydvtV_F6iuv1gkQuhHy2WSFru_N3XVfUDXL7s) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Github Refresh Token
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

No description available.

## PoC

```yaml
id: github-refresh-token

info:
  name: Github Refresh Token
  author: tanq16
  severity: high
  tags: file,keys,token,github
file:
  - extensions:
      - all

    extractors:
      - type: regex
        regex:
          - "ghr_.{76}"
# digest: 4a0a00473045022100c4a1d6f24fa423726b95dc7baf65ad18a436efe50a777e68d78a91ef9e6375a0022060545d73126289eb1a5334eb3bdf8a8d598cb62e925abf6e52a4f81bdd3b09fb:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_github-refresh-token-github-refresh-token.yaml`](../../pocs/2025/2025_github-refresh-token-github-refresh-token.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/file/keys/github/github-refresh-token.yaml
- https://docs.github.com/en/apps/creating-github-apps/authenticating-with-a-github-app/refreshing-user-access-tokens
- https://github.com/cvega/githubapp-token-refresh
- https://docs.github.com/en/apps/creating-github-apps/authenticating-with-a-github-app/generating-a-user-access-token-for-a-github-app
- https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/token-expiration-and-revocation
- https://github.com/nextauthjs/next-auth/discussions/4416
- https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens
- https://www.reddit.com/r/Supabase/comments/1l5j57n/refresh_github_access_token/
- https://medium.com/@evaGachirwa/how-to-update-github-access-after-the-expiration-of-the-personal-access-token-c02ff4ff7369
- https://stackoverflow.com/questions/70283510/how-to-update-a-github-access-token-via-command-line
