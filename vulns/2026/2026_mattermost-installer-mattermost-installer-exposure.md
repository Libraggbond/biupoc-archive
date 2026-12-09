---
title: 'mattermost-installer: Mattermost - Installer Exposure'
cve: ''
severity: 高危
type: ''
vendor: mattermost
product: mattermost_server
published: '2026-12-04'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/mattermost-installer.yaml
biupoc_url: https://poc.biu.life/ti/1Z6qfSp7RvidEHYYKJEiAH4Y8PrMJFU4BQP70OMkRuZOSQPn_0_9a4yCoqLKFK6U2S3j_VrrWPz39xgHjziu
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/mattermost-installer.yaml
---

# mattermost-installer: Mattermost - Installer Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/1Z6qfSp7RvidEHYYKJEiAH4Y8PrMJFU4BQP70OMkRuZOSQPn_0_9a4yCoqLKFK6U2S3j_VrrWPz39xgHjziu) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：mattermost_server
- **收录日期**：2026-12-04
- **PoC 状态**：Public

## 描述

Mattermost contains an installer exposure caused by the first account created on a server without users receiving the system_admin role while email sign-up is enabled by default, letting remote attackers register first and take full control of the server.

## PoC

```yaml
id: mattermost-installer

info:
  name: Mattermost - Installer Exposure
  author: s4e-io
  severity: high
  description: |
    Mattermost contains an installer exposure caused by the first account created on a server without users receiving the system_admin role while email sign-up is enabled by default, letting remote attackers register first and take full control of the server.
  reference:
    - https://github.com/mattermost/mattermost
    - https://docs.mattermost.com/deployment-guide/quick-start-evaluation.html
    - https://github.com/mattermost/mattermost/blob/v12.1.0/server/channels/app/users/users.go#L49-L55
  classification:
    cpe: cpe:2.3:a:mattermost:mattermost_server:*:*:*:*:*:*:*:*
  metadata:
    max-request: 1
    verified: true
    vendor: mattermost
    product: mattermost_server
    shodan-query: http.title:"Mattermost"
    fofa-query: title="Mattermost"
  tags: misconfig,exposure,install,mattermost

http:
  - raw:
      - |
        GET /api/v4/config/client?format=old HTTP/1.1
        Host: {{Hostname}}

    matchers:
      - type: dsl
        dsl:
          - 'regex("\"NoAccounts\"\\s*:\\s*\"true\"", body)'
          - 'regex("\"EnableUserCreation\"\\s*:\\s*\"true\"", body)'
          - 'regex("\"EnableSignUpWithEmail\"\\s*:\\s*\"true\"", body)'
          - 'status_code == 200'
        condition: and

    extractors:
      - type: json
        json:
          - '.Version'
# digest: 4a0a004730450221008a935d0bd95080a8cfceca6bce6f851157a0a2a78f7feca0dd6c8ab21df1c73c022052312a8fd7185bfc6af1653d58aead2a3a64ccec32802e0585e83724b2634383:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_mattermost-installer-mattermost-installer-exposure.yaml`](../../pocs/2026/2026_mattermost-installer-mattermost-installer-exposure.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/mattermost-installer.yaml
