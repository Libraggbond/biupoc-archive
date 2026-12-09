---
title: 'github-app-token: Github App Token'
cve: ''
severity: 中危
type: ''
vendor: ''
product: github app token
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/file/keys/github/github-app-token.yaml
biupoc_url: https://poc.biu.life/ti/otmmpwB2eycW1tNvKg4XBsWTIzOIsS39RJlzo_vI6KPq45o0HPQNKARLGaBott3MW2NuvA
references:
- https://github.com/actions/create-github-app-token
- https://docs.github.com/en/apps/creating-github-apps/authenticating-with-a-github-app/generating-an-installation-access-token-for-a-github-app
- https://github.com/marketplace/actions/github-app-token
- https://docs.github.com/en/apps/creating-github-apps/authenticating-with-a-github-app
- https://github.com/tibdex/github-app-token
- https://docs.github.com/en/apps/creating-github-apps/authenticating-with-a-github-app/generating-a-user-access-token-for-a-github-app
- https://aembit.io/blog/replacing-a-github-personal-access-token-with-a-github-application/
- https://medium.com/@tiwari09abhi/github-app-token-authorization-a-complete-guide-169461f2953f
- https://docs.github.com/en/apps/creating-github-apps/authenticating-with-a-github-app/making-authenticated-api-requests-with-a-github-app-in-a-github-actions-workflow
- https://stackoverflow.com/questions/77325437/how-do-i-get-an-github-app-installation-token-to-authenticate-cloning-a-reposito
---

# github-app-token: Github App Token

> 数据来源：[BiuPoC](https://poc.biu.life/ti/otmmpwB2eycW1tNvKg4XBsWTIzOIsS39RJlzo_vI6KPq45o0HPQNKARLGaBott3MW2NuvA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：github app token
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

No description available.

## PoC

```yaml
id: github-app-token

info:
  name: Github App Token
  author: tanq16,DhiyaneshDK
  severity: medium
  tags: keys,file,token,github
file:
  - extensions:
      - all

    extractors:
      - type: regex
        regex:
          - "\b((?:ghu|ghs)_[a-zA-Z0-9]{36})\b"
# digest: 490a0046304402202825d7d08540a3be19c4af652b51915ff4242e1612004806cfde0efe6c7160990220253d933bad841de8086fd8d1ae10445c34dc4cea53015cb7b875391a0031fbed:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_github-app-token-github-app-token.yaml`](../../pocs/2025/2025_github-app-token-github-app-token.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/file/keys/github/github-app-token.yaml
- https://github.com/actions/create-github-app-token
- https://docs.github.com/en/apps/creating-github-apps/authenticating-with-a-github-app/generating-an-installation-access-token-for-a-github-app
- https://github.com/marketplace/actions/github-app-token
- https://docs.github.com/en/apps/creating-github-apps/authenticating-with-a-github-app
- https://github.com/tibdex/github-app-token
- https://docs.github.com/en/apps/creating-github-apps/authenticating-with-a-github-app/generating-a-user-access-token-for-a-github-app
- https://aembit.io/blog/replacing-a-github-personal-access-token-with-a-github-application/
- https://medium.com/@tiwari09abhi/github-app-token-authorization-a-complete-guide-169461f2953f
- https://docs.github.com/en/apps/creating-github-apps/authenticating-with-a-github-app/making-authenticated-api-requests-with-a-github-app-in-a-github-actions-workflow
- https://stackoverflow.com/questions/77325437/how-do-i-get-an-github-app-installation-token-to-authenticate-cloning-a-reposito
