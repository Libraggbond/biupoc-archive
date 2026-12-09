---
title: 'readeck-installer: Readeck - Installer Exposure'
cve: ''
severity: 高危
type: ''
vendor: readeck
product: readeck
published: '2026-12-08'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/readeck-installer.yaml
biupoc_url: https://poc.biu.life/ti/PZoVmRD9WbqWCAfB8dw1sIPoVQHKJnC4ldC6tU87udex-LDqap6iDpOJns6R1fbnLm1ZaZBIzpkxFdCB
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/readeck-installer.yaml
---

# readeck-installer: Readeck - Installer Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/PZoVmRD9WbqWCAfB8dw1sIPoVQHKJnC4ldC6tU87udex-LDqap6iDpOJns6R1fbnLm1ZaZBIzpkxFdCB) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：readeck
- **收录日期**：2026-12-08
- **PoC 状态**：Public

## 描述

Readeck has not been set up yet. Until the first user exists, every page redirects to the unauthenticated /onboarding form, and the account created there is placed in the admin group. A remote attacker who reaches the instance first can create that account and take over the server, its users and its saved content.

## PoC

```yaml
id: readeck-installer

info:
  name: Readeck - Installer Exposure
  author: MrCyberDuck
  severity: high
  description: |
    Readeck has not been set up yet. Until the first user exists, every page redirects to the unauthenticated /onboarding form, and the account created there is placed in the admin group. A remote attacker who reaches the instance first can create that account and take over the server, its users and its saved content.
  impact: |
    An unauthenticated attacker can create the first Readeck account and gain administrator access to the instance, including user management and all bookmarks saved later.
  remediation: |
    Complete the onboarding with your own administrator account before exposing Readeck to the network, or create the first user with the "readeck user" command.
  reference:
    - https://readeck.org/en/docs/
    - https://codeberg.org/readeck/readeck
  metadata:
    verified: true
    max-request: 2
    vendor: readeck
    product: readeck
    shodan-query: http.title:"Welcome to Readeck!"
    fofa-query: title="Welcome to Readeck!"
  tags: misconfig,exposure,install,readeck,vuln

flow: http(1) && http(2)

http:
  - method: GET
    path:
      - "{{BaseURL}}/api/info"

    matchers:
      - type: dsl
        dsl:
          - 'contains_all(body, "\"version\":", "\"canonical\":")'
          - 'contains(content_type, "application/json")'
          - 'status_code == 200'
        condition: and
        internal: true

    extractors:
      - type: json
        name: version
        json:
          - '.version.canonical'
        internal: true

  - method: GET
    path:
      - "{{BaseURL}}/onboarding"

    matchers:
      - type: dsl
        dsl:
          - 'contains_all(body, " - Readeck</title>", "action=\"/onboarding\"", "name=\"username\"", "name=\"password\"", "name=\"email\"")'
          - 'contains(content_type, "text/html")'
          - 'status_code == 200'
        condition: and

    extractors:
      - type: dsl
        dsl:
          - version
# digest: 490a004630440220750676b66d9b8769ef48f97db97cf360df01e28564fc3121129544b97fbf02af02206d59d05f5011ed50185f0d6e97d533ada8a8c1c13b35a06eb09e1d0dfede10f9:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_readeck-installer-readeck-installer-exposure.yaml`](../../pocs/2026/2026_readeck-installer-readeck-installer-exposure.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/readeck-installer.yaml
