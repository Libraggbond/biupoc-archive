---
title: 'github-personal-token: Github Personal Token'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Github Personal Token
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/file/keys/github/github-personal-token.yaml
biupoc_url: https://poc.biu.life/ti/18RieGu5qbzSDg6EM376OmAa2PNkmWCC3tePnyLrRJSYB4D-xfmeu_QnDFKYdQm4szMOVNN_RP6P
references:
- https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens
- https://github.com/settings/tokens
- https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/creating-a-personal-access-token
- https://stackoverflow.com/questions/18935539/authenticate-with-github-using-a-token
- https://www.theserverside.com/blog/Coffee-Talk-Java-News-Stories-and-Opinions/How-to-create-a-GitHub-Personal-Access-Token-example
- https://everhour.com/blog/github-personal-access-token/
- https://github.com/orgs/community/discussions/23419
- https://chrisyeh96.github.io/2021/08/13/github-personal-access-tokens.html
- https://learn.microsoft.com/en-us/purview/sit-defn-github-personal-access-token
- https://happygitwithr.com/https-pat
---

# github-personal-token: Github Personal Token

> 数据来源：[BiuPoC](https://poc.biu.life/ti/18RieGu5qbzSDg6EM376OmAa2PNkmWCC3tePnyLrRJSYB4D-xfmeu_QnDFKYdQm4szMOVNN_RP6P) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Github Personal Token
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

No description available.

## PoC

```yaml
id: github-personal-token

info:
  name: Github Personal Token
  author: geeknik
  severity: high
  tags: file,keys,token,github
file:
  - extensions:
      - all

    extractors:
      - type: regex
        regex:
          - "ghp_.{36}"
          - "github_pat_.{82}"
# digest: 4a0a00473045022100fa9b11811b91a5e1762d69303eb10b54ced7b1515c8b3587e7a32043dc967496022069cd843350573ef290d82fdc3015d5477421fcca6c86bae004027cf87a432b26:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_github-personal-token-github-personal-token.yaml`](../../pocs/2025/2025_github-personal-token-github-personal-token.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/file/keys/github/github-personal-token.yaml
- https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens
- https://github.com/settings/tokens
- https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/creating-a-personal-access-token
- https://stackoverflow.com/questions/18935539/authenticate-with-github-using-a-token
- https://www.theserverside.com/blog/Coffee-Talk-Java-News-Stories-and-Opinions/How-to-create-a-GitHub-Personal-Access-Token-example
- https://everhour.com/blog/github-personal-access-token/
- https://github.com/orgs/community/discussions/23419
- https://chrisyeh96.github.io/2021/08/13/github-personal-access-tokens.html
- https://learn.microsoft.com/en-us/purview/sit-defn-github-personal-access-token
- https://happygitwithr.com/https-pat
