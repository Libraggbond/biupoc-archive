---
title: 'changedetection-unauth: Changedetection.io Dashboard - Exposure'
cve: ''
severity: 中危
type: ''
vendor: webtechnologies
product: changedetection
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/changedetection-unauth.yaml
biupoc_url: https://poc.biu.life/ti/x-lIql6FGMMtEKe09aqUy4z0TgMVUoD3o-gwJUI-ae4050vyWIO1uQBY9_itG9OC--QYqkCSViAv-r9h_sPpxJuncXC7y-eaa8Ko
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.9.3
- https://github.com/projectdiscovery/nuclei-templates
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/changedetection-unauth.yaml
---

# changedetection-unauth: Changedetection.io Dashboard - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/x-lIql6FGMMtEKe09aqUy4z0TgMVUoD3o-gwJUI-ae4050vyWIO1uQBY9_itG9OC--QYqkCSViAv-r9h_sPpxJuncXC7y-eaa8Ko) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：changedetection
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Changedetection.io unauth panel detected.

## PoC

```yaml
id: changedetection-unauth

info:
  name: Changedetection.io Dashboard - Exposure
  author: ritikchaddha
  severity: medium
  description: |
    Changedetection.io unauth panel detected.
  metadata:
    verified: true
    max-request: 1
    shodan-query: html:"Change Detection"
  tags: changedetection,unauth,exposure,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - 'SETTINGS</a>'
          - 'Change Detection'
        condition: and
        case-insensitive: true

      - type: status
        status:
          - 200
# digest: 4a0a0047304502206d7536f101da5bec2baf986471fa71760d07923b1ddab8d900ad81c9ecd05dd0022100a936dbb7afaa2b8c43898fee5698475a64fb3aaf62192ac0d11574d689df192f:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_changedetection-unauth-changedetection-io-dashboard-exposure.yaml`](../../pocs/2025/2025_changedetection-unauth-changedetection-io-dashboard-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/changedetection-unauth.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.9.3
- https://github.com/projectdiscovery/nuclei-templates
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/changedetection-unauth.yaml
