---
title: 'glitchtip-public-signup: Gitea Public Registration Enabled'
cve: ''
severity: 中危
type: ''
vendor: gitea
product: Gitea
published: '2026-04-09'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/glitchtip/glitchtip-public-signup.yaml
biupoc_url: https://poc.biu.life/ti/X5ebKles5uRjdSD5QDA58WestH_SwypOB6FZCCg9F-iarjT0sgzJM3Z8MH-cxycUcW5FrUBBfUVab34E10KCYgYrTHpiRkf1X8vdzF5EAA
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/glitchtip/glitchtip-public-signup.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/gitea-public-signup.yaml
- https://s4e.io/tools/gitea-public-registration-enabled-security-misconfiguration-scanner
- https://glitchtip.com/documentation/install
- https://s4e.io/tools/gitea-public-registration-enabled-detection-scanner
---

# glitchtip-public-signup: Gitea Public Registration Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/X5ebKles5uRjdSD5QDA58WestH_SwypOB6FZCCg9F-iarjT0sgzJM3Z8MH-cxycUcW5FrUBBfUVab34E10KCYgYrTHpiRkf1X8vdzF5EAA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Gitea
- **收录日期**：2026-04-09
- **PoC 状态**：Public

## 描述

A misconfiguration in GlitchTip allows arbitrary users to sign up.

## PoC

```yaml
id: glitchtip-public-signup

info:
  name: Gitea Public Registration Enabled
  author: DhiyaneshDk
  severity: medium
  description: |
    A misconfiguration in GlitchTip allows arbitrary users to sign up.
  reference:
    - https://glitchtip.com/documentation/install
  metadata:
    verified: true
    max-request: 1
    shodan-query: html:"GlitchTip"
  tags: misconfig,glitchtip,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/api/settings/'

    matchers-condition: and
    matchers:
      - type: word
        words:
          - '"enableUserRegistration": true'
          - 'enableSocialAppsUserRegistration'
        condition: and

      - type: status
        status:
          - 200
# digest: 4a0a0047304502206f3b8ffd6733a3f7cee70cb7837fef4331245e033598f46e67aaca2f51c41f910221009e59f82ce8a73956b5b69130245420fd76965cc0e9ad90e07a58ba1dfd5a452a:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_glitchtip-public-signup-gitea-public-registration-enabled.yaml`](../../pocs/2026/2026_glitchtip-public-signup-gitea-public-registration-enabled.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/glitchtip/glitchtip-public-signup.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/gitea-public-signup.yaml
- https://s4e.io/tools/gitea-public-registration-enabled-security-misconfiguration-scanner
- https://glitchtip.com/documentation/install
- https://s4e.io/tools/gitea-public-registration-enabled-detection-scanner
