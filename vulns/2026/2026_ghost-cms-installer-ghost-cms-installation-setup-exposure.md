---
title: 'ghost-cms-installer: Ghost CMS Installation Setup - Exposure'
cve: ''
severity: 高危
type: ''
vendor: ''
product: ghostcmsinstaller
published: '2026-03-25'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/ghost-cms-installer.yaml
biupoc_url: https://poc.biu.life/ti/7DhQu2kFp7CGEfYUar6bx043r183D7W6btc5UuP3CJMk9byL7r5HXdFRFAKxqNrc-a0cCjh7o_6BVxbzEc2AJJkpLqwb6mixvGOofRk
references:
- https://pentest-tools.com/vulnerabilities-exploits/ghost-cms-installation-setup-exposure_29044
- https://github.com/projectdiscovery/nuclei-templates
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.4.1
- https://cve.imfht.com/poc_detail/3df9251dc06602e62ffc630fd8d88d71797df450
- https://s4e.io/tools/ghost-cms-installation-setup-exposure-4351
- https://github.com/runZeroInc/nuclei-templates/blob/main/.new-additions
---

# ghost-cms-installer: Ghost CMS Installation Setup - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/7DhQu2kFp7CGEfYUar6bx043r183D7W6btc5UuP3CJMk9byL7r5HXdFRFAKxqNrc-a0cCjh7o_6BVxbzEc2AJJkpLqwb6mixvGOofRk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：ghostcmsinstaller
- **收录日期**：2026-03-25
- **PoC 状态**：Public

## 描述

Detected Ghost CMS installation setup wizard accessible without authentication. An unauthenticated remote attacker can navigate to/ghost/#/setup and complete the installation to gain full owner-level administrative control of the site.

## PoC

```yaml
id: ghost-cms-installer

info:
  name: Ghost CMS Installation Setup - Exposure
  author: 0x_Akoko
  severity: high
  description: |
    Detected Ghost CMS installation setup wizard accessible without authentication. An unauthenticated remote attacker can navigate to
    /ghost/#/setup and complete the installation to gain full owner-level administrative control of the site.
  reference:
    - https://ghost.org/docs/install/
    - https://ghost.org/docs/config/
    - https://github.com/TryGhost/Ghost
  metadata:
    max-request: 1
    verified: true
    fofa-query: app="Ghost-CMS"
    shodan-query: http.component:"Ghost"
  tags: ghost,cms,exposure,setup,takeover,unauth

http:
  - method: GET
    path:
      - "{{BaseURL}}/ghost/api/admin/authentication/setup/"
      - "{{BaseURL}}/ghost/api/v3/admin/authentication/setup/"

    stop-at-first-match: true
    host-redirects: true
    max-redirects: 2

    matchers:
      - type: dsl
        dsl:
          - 'status_code == 200'
          - 'contains(content_type, "application/json")'
          - 'contains_all(body, "\"setup\"", "\"status\"", "false")'
        condition: and
# digest: 490a0046304402201f06efa3a0f6361090f1d87b4616d443a2455b9d6952546b0a079356ee0965d6022040a342f449e075a02056915c05f69e99ba94d83155721c97186deadf07ec4afc:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_ghost-cms-installer-ghost-cms-installation-setup-exposure.yaml`](../../pocs/2026/2026_ghost-cms-installer-ghost-cms-installation-setup-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/ghost-cms-installer.yaml
- https://pentest-tools.com/vulnerabilities-exploits/ghost-cms-installation-setup-exposure_29044
- https://github.com/projectdiscovery/nuclei-templates
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.4.1
- https://cve.imfht.com/poc_detail/3df9251dc06602e62ffc630fd8d88d71797df450
- https://s4e.io/tools/ghost-cms-installation-setup-exposure-4351
- https://github.com/runZeroInc/nuclei-templates/blob/main/.new-additions
