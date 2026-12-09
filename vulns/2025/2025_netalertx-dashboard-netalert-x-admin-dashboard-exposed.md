---
title: 'netalertx-dashboard: NetAlert X Admin Dashboard - Exposed'
cve: ''
severity: 中危
type: ''
vendor: jokob-sk
product: NetAlert X Admin Dashboard
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/netalertx-dashboard.yaml
biupoc_url: https://poc.biu.life/ti/Ux5Jqmi6WVqMlLpb21HBNLsy4tF76lmThc3r3PRi4vIl8Nyze4qaWe16BbCtUk_laB-XOz2g9jpnF_TMSRBIEz6hTsJu94Ji
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.3
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposed-panels/netalertx-dashboard.yaml
- https://github.com/netalertx/NetAlertX
- https://netalertx.com/
- https://docs.netalertx.com/
- https://rhinosecuritylabs.com/research/cve-2024-46506-rce-in-netalertx/
- https://github.com/netalertx/NetAlertX/issues
---

# netalertx-dashboard: NetAlert X Admin Dashboard - Exposed

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Ux5Jqmi6WVqMlLpb21HBNLsy4tF76lmThc3r3PRi4vIl8Nyze4qaWe16BbCtUk_laB-XOz2g9jpnF_TMSRBIEz6hTsJu94Ji) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：NetAlert X Admin Dashboard
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Unauthorized access to the NetAlert X Admin Dashboard.

## PoC

```yaml
id: netalertx-dashboard

info:
  name: NetAlert X Admin Dashboard - Exposed
  author: s4e-io
  severity: medium
  description: |
    Unauthorized access to the NetAlert X Admin Dashboard.
  reference:
    - https://github.com/jokob-sk/NetAlertX
  metadata:
    verified: true
    max-request: 2
    vendor: jokob-sk
    product: netalertx
    fofa-query: "NetAlert X"
  tags: netalertx,unauth,dashboard,misconfig,discovery

http:
  - method: GET
    path:
      - "{{BaseURL}}"
      - "{{BaseURL}}/devices.php"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "<title>NetAlertX"
          - "Sign out</a>"
          - "My Devices"
        condition: and

      - type: status
        status:
          - 200
# digest: 4a0a004730450221009fbd909238e90e62994a912a021935a16475b7bdabde0fa538182ce9721eedfe02204f74b5b647975a70c296c9ccc489489af78c9cbd2e013fa027d627c3008d5018:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_netalertx-dashboard-netalert-x-admin-dashboard-exposed.yaml`](../../pocs/2025/2025_netalertx-dashboard-netalert-x-admin-dashboard-exposed.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/netalertx-dashboard.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.3
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposed-panels/netalertx-dashboard.yaml
- https://github.com/netalertx/NetAlertX
- https://netalertx.com/
- https://docs.netalertx.com/
- https://rhinosecuritylabs.com/research/cve-2024-46506-rce-in-netalertx/
- https://github.com/netalertx/NetAlertX/issues
