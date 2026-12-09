---
title: 'gitea-public-signup: Gitea Public Registration Enabled'
cve: ''
severity: 高危
type: ''
vendor: gitea
product: gitea
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/gitea-public-signup.yaml
biupoc_url: https://poc.biu.life/ti/Tdau2ufZDPNz_9CGtHPA217Ska9FpRP6OUM7750gWsFNFMmP_qC28DJncg_NwJgAVhG8IUP9WuyrXqoOXpgEvx3nTVGFMyis
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/gitea-public-signup.yaml
- https://s4e.io/tools/gitea-public-registration-enabled-security-misconfiguration-scanner
- https://forum.gitea.com/t/registration-enabled-but-registration-button-not-available/5879
- https://docs.gitea.com/administration/config-cheat-sheet
- https://github.com/go-gitea/gitea/issues/22168
---

# gitea-public-signup: Gitea Public Registration Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Tdau2ufZDPNz_9CGtHPA217Ska9FpRP6OUM7750gWsFNFMmP_qC28DJncg_NwJgAVhG8IUP9WuyrXqoOXpgEvx3nTVGFMyis) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：gitea
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

A misconfiguration in Gitea allows arbitrary users to sign up and read code hosted on the service.

## PoC

```yaml
id: gitea-public-signup

info:
  name: Gitea Public Registration Enabled
  author: edoardottt
  severity: high
  description: |
    A misconfiguration in Gitea allows arbitrary users to sign up and read code hosted on the service.
  reference:
    - https://www.youtube.com/watch?v=oHhofSj9lEM&t=157s
    - https://gitea.io/en-us/
  classification:
    cpe: cpe:2.3:a:gitea:gitea:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: gitea
    product: gitea
    shodan-query: html:"Powered by Gitea"
  tags: misconfig,gitea,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/user/sign_up'

    matchers-condition: and
    matchers:
      - type: word
        words:
          - 'Powered by Gitea'
          - 'Register -'
        condition: and

      - type: word
        part: body
        words:
          - "Registration is disabled. Please contact your site administrator."
        negative: true

      - type: status
        status:
          - 200
# digest: 4b0a00483046022100d75cbd2632cc1832534e160df16256c74afe1c788282695dfbf0a79526f68b3f022100dd0f4025523796399dbb65c7ddc0df77fcd5db366355fe622a1caf6761561875:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gitea-public-signup-gitea-public-registration-enabled.yaml`](../../pocs/2025/2025_gitea-public-signup-gitea-public-registration-enabled.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/gitea-public-signup.yaml
- https://s4e.io/tools/gitea-public-registration-enabled-security-misconfiguration-scanner
- https://forum.gitea.com/t/registration-enabled-but-registration-button-not-available/5879
- https://docs.gitea.com/administration/config-cheat-sheet
- https://github.com/go-gitea/gitea/issues/22168
