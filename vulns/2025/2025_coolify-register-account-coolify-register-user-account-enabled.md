---
title: 'coolify-register-account: Coolify Register User Account - Enabled'
cve: ''
severity: 中危
type: ''
vendor: ''
product: coolify-register-account
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/coolify-register-account.yaml
biupoc_url: https://poc.biu.life/ti/ou20JWrkSmso5Tnv8LCEL7hgsuunK_vZ19vXYT6fSzbKaP6Fa1d3PN1l0fwWjP6Bm477MpAQkFH3UqH5hmnOeQs6lx4a8zb1NeQ
references:
- https://mygit.osfipin.com/release/164801231
- https://github.com/coollabsio/coolify/issues/8042
- https://coolify.io/docs/get-started/installation
- https://coolify.io/docs/knowledge-base/oauth
- https://github.com/coollabsio/coolify/issues/2399
- https://app.coolify.io/register
- https://coolify.io/docs/knowledge-base/create-root-user-with-env
- https://github.com/projectdiscovery/nuclei-templates
---

# coolify-register-account: Coolify Register User Account - Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ou20JWrkSmso5Tnv8LCEL7hgsuunK_vZ19vXYT6fSzbKaP6Fa1d3PN1l0fwWjP6Bm477MpAQkFH3UqH5hmnOeQs6lx4a8zb1NeQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：coolify-register-account
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Exposed Coolify user register page.

## PoC

```yaml
id: coolify-register-account

info:
  name: Coolify Register User Account - Enabled
  author: DhiyaneshDk
  severity: medium
  description: |
    Exposed Coolify user register page.
  metadata:
    verified: true
    max-request: 1
    shodan-query: html:"Coolify" html:"register"
  tags: coolify,register,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/register"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - 'Password again'
          - 'Coolify'
        condition: and

      - type: status
        status:
          - 200
# digest: 490a00463044022037ef9857f22875a407c06b0ec0522452713416feeb117cd5dd324b0e57ddd49402200102237e502df7ed2553129af6be744b2e36503ea8bd0cb83948c6c45778f84f:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_coolify-register-account-coolify-register-user-account-enabled.yaml`](../../pocs/2025/2025_coolify-register-account-coolify-register-user-account-enabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/coolify-register-account.yaml
- https://mygit.osfipin.com/release/164801231
- https://github.com/coollabsio/coolify/issues/8042
- https://coolify.io/docs/get-started/installation
- https://coolify.io/docs/knowledge-base/oauth
- https://github.com/coollabsio/coolify/issues/2399
- https://app.coolify.io/register
- https://coolify.io/docs/knowledge-base/create-root-user-with-env
- https://github.com/projectdiscovery/nuclei-templates
