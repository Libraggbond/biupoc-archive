---
title: 'github-personal-access: GitHub Personal Access Token'
cve: ''
severity: 高危
type: ''
vendor: ''
product: github-personal-access
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/tokens/github/github-personal-access.yaml
biupoc_url: https://poc.biu.life/ti/yci9dRbivYAM-XudiVlYsLtZmyf2ydTScJhbgI_WmPNVkCbiSnWrbz6NAu9zWInERk41kXxyYL2P53Kz2b848ac1HQ
references:
- https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens
- https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/creating-a-personal-access-token
- https://github.com/settings/tokens
- https://stackoverflow.com/questions/18935539/authenticate-with-github-using-a-token
- https://www.theserverside.com/blog/Coffee-Talk-Java-News-Stories-and-Opinions/How-to-create-a-GitHub-Personal-Access-Token-example
- https://everhour.com/blog/github-personal-access-token/
- https://docs.catalyst.zoho.com/en/tutorials/githubbot/java/generate-personal-access-token/
- https://blog.devops.dev/remote-authentication-using-personal-access-tokens-on-github-com-e707646d2f8b
- https://happygitwithr.com/https-pat
- https://learn.microsoft.com/en-us/purview/sit-defn-github-personal-access-token
---

# github-personal-access: GitHub Personal Access Token

> 数据来源：[BiuPoC](https://poc.biu.life/ti/yci9dRbivYAM-XudiVlYsLtZmyf2ydTScJhbgI_WmPNVkCbiSnWrbz6NAu9zWInERk41kXxyYL2P53Kz2b848ac1HQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：github-personal-access
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

No description available.

## PoC

```yaml
id: github-personal-access

info:
  name: GitHub Personal Access Token
  author: DhiyaneshDK
  severity: high
  reference:
    - https://github.com/praetorian-inc/noseyparker/blob/main/crates/noseyparker/data/default/builtin/rules/github.yml
    - https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/about-authentication-to-github
    - https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/creating-a-personal-access-token
    - https://github.blog/2021-04-05-behind-githubs-new-authentication-token-formats/
  metadata:
    verified: true
    max-request: 1
  tags: github,token,exposure,vuln,third-party

flow: http(1) && http(2)

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    extractors:
      - type: regex
        part: body
        name: token
        regex:
          - '\b(ghp_[a-zA-Z0-9]{36})\b'
        internal: true

  - raw:
      - |
        @Host: https://api.github.com:443
        GET /user HTTP/1.1
        Host: api.github.com
        Authorization: Basic {{base64('user:' + token)}}

    disable-path-automerge: true
    matchers:
      - type: word
        part: body
        words:
          - '"login":'
          - '"avatar_url":'
        condition: and

    extractors:
      - type: dsl
        dsl:
          - token
# digest: 4b0a00483046022100c4567741a8a7cd12b29766d7dd5f0d5a6df41e73bc014193eb39b68fd6b35a44022100933152b98a28ae94b01fab758ff9b347bd69c370b5004c3d17a1115d77281898:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_github-personal-access-github-personal-access-token.yaml`](../../pocs/2025/2025_github-personal-access-github-personal-access-token.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/tokens/github/github-personal-access.yaml
- https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens
- https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/creating-a-personal-access-token
- https://github.com/settings/tokens
- https://stackoverflow.com/questions/18935539/authenticate-with-github-using-a-token
- https://www.theserverside.com/blog/Coffee-Talk-Java-News-Stories-and-Opinions/How-to-create-a-GitHub-Personal-Access-Token-example
- https://everhour.com/blog/github-personal-access-token/
- https://docs.catalyst.zoho.com/en/tutorials/githubbot/java/generate-personal-access-token/
- https://blog.devops.dev/remote-authentication-using-personal-access-tokens-on-github-com-e707646d2f8b
- https://happygitwithr.com/https-pat
- https://learn.microsoft.com/en-us/purview/sit-defn-github-personal-access-token
