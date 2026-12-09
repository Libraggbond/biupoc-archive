---
title: 'npm-access-token: NPM Access Token (fine-grained)'
cve: ''
severity: 高危
type: ''
vendor: npmjs
product: npm
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/tokens/npm/npm-access-token.yaml
biupoc_url: https://poc.biu.life/ti/_CeQ6enOZ84yDavoXUYF9Awm4MLU-g5SNJXFniOQ6xVS7nfiZY7QfsvGnzQHD9mLhblpZYRxc3NjbZjPJgEZY687
references:
- https://docs.npmjs.com/about-access-tokens/
- https://docs.npmjs.com/creating-and-viewing-access-tokens/
- https://github.blog/changelog/2025-09-29-strengthening-npm-security-important-changes-to-authentication-and-token-management/
- https://github.blog/changelog/2025-11-05-npm-security-update-classic-token-creation-disabled-and-granular-token-changes/
- https://docs.npmjs.com/trusted-publishers/
- https://api-docs.npmjs.com/
- https://github.com/github/roadmap/issues/556
- https://github.blog/changelog/2022-08-31-packages-fine-grained-permissions-and-organization-level-publishing-are-now-available-for-the-github-packages-npm-registry/
- https://github.blog/changelog/2022-12-06-new-npm-features-for-secure-publishing-and-safe-consumption/
- https://docs.github.com/packages/working-with-a-github-packages-registry/working-with-the-npm-registry
---

# npm-access-token: NPM Access Token (fine-grained)

> 数据来源：[BiuPoC](https://poc.biu.life/ti/_CeQ6enOZ84yDavoXUYF9Awm4MLU-g5SNJXFniOQ6xVS7nfiZY7QfsvGnzQHD9mLhblpZYRxc3NjbZjPJgEZY687) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：npm
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

No description available.

## PoC

```yaml
id: npm-access-token

info:
  name: NPM Access Token (fine-grained)
  author: DhiyaneshDK
  severity: high
  reference:
    - https://github.com/praetorian-inc/noseyparker/blob/main/crates/noseyparker/data/default/builtin/rules/npm.yml
    - https://docs.npmjs.com/about-access-tokens
    - https://github.com/github/roadmap/issues/557
    - https://github.blog/changelog/2022-12-06-limit-scope-of-npm-tokens-with-the-new-granular-access-tokens/
  classification:
    cwe-id: CWE-522,CWE-540
    cpe: cpe:2.3:a:npmjs:npm:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: npmjs
    product: npm
  tags: npm,token,exposure,vuln,third-party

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
          - "(npm_[A-Za-z0-9]{36})"
        internal: true

  - raw:
      - |
        @Host: https://registry.npmjs.org:443
        GET /-/whoami HTTP/1.1
        Host: registry.npmjs.org
        Authorization: Bearer {{token}}

    disable-path-automerge: true
    matchers:
      - type: dsl
        dsl:
          - 'status_code == 200'
          - 'contains(body, "username")'
          - 'contains(content_type, "application/json")'
        condition: and

    extractors:
      - type: dsl
        dsl:
          - token
# digest: 4a0a004730450220216236a03986877a9dd8546f1a418a6d7a2491f3512276f53387e45a1dea37d5022100ae175e6e4d7309b54b82f3141d2cfb5b96ff8bfbc72efd5923998cd5362cffae:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_npm-access-token-npm-access-token-fine-grained.yaml`](../../pocs/2025/2025_npm-access-token-npm-access-token-fine-grained.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/tokens/npm/npm-access-token.yaml
- https://docs.npmjs.com/about-access-tokens/
- https://docs.npmjs.com/creating-and-viewing-access-tokens/
- https://github.blog/changelog/2025-09-29-strengthening-npm-security-important-changes-to-authentication-and-token-management/
- https://github.blog/changelog/2025-11-05-npm-security-update-classic-token-creation-disabled-and-granular-token-changes/
- https://docs.npmjs.com/trusted-publishers/
- https://api-docs.npmjs.com/
- https://github.com/github/roadmap/issues/556
- https://github.blog/changelog/2022-08-31-packages-fine-grained-permissions-and-organization-level-publishing-are-now-available-for-the-github-packages-npm-registry/
- https://github.blog/changelog/2022-12-06-new-npm-features-for-secure-publishing-and-safe-consumption/
- https://docs.github.com/packages/working-with-a-github-packages-registry/working-with-the-npm-registry
