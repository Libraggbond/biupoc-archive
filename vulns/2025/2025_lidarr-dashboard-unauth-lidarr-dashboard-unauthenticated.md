---
title: 'lidarr-dashboard-unauth: Lidarr Dashboard - Unauthenticated'
cve: ''
severity: 中危
type: ''
vendor: ''
product: lidarr-dashboard-unauth
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/lidarr-dashboard-unauth.yaml
biupoc_url: https://poc.biu.life/ti/jzioOsF39VF3vZG-NP2AkyC8K2LfhJKfJy82iCj0MybS0EDmtLSa6C4CfhHZycKVeNQ0Uvn1hTMuhFgHcX1tuBMtX7IRBA
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/lidarr-dashboard-unauth.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.9.4
- https://github.com/projectdiscovery/nuclei-templates/releases
- https://github.com/projectdiscovery/nuclei-templates
---

# lidarr-dashboard-unauth: Lidarr Dashboard - Unauthenticated

> 数据来源：[BiuPoC](https://poc.biu.life/ti/jzioOsF39VF3vZG-NP2AkyC8K2LfhJKfJy82iCj0MybS0EDmtLSa6C4CfhHZycKVeNQ0Uvn1hTMuhFgHcX1tuBMtX7IRBA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：lidarr-dashboard-unauth
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Exposed Lidarr was detected which can lead to sensitive information disclosure.

## PoC

```yaml
id: lidarr-dashboard-unauth

info:
  name: Lidarr Dashboard - Unauthenticated
  author: ProjectDiscoveryAI
  severity: medium
  description: |
    Exposed Lidarr was detected which can lead to sensitive information disclosure.
  metadata:
    verified: true
    max-request: 1
    shodan-query: title:"Lidarr"
  tags: lidarr,dashboard,exposure,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    host-redirects: true
    max-redirects: 2

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "<title>Lidarr</title>"

      - type: word
        part: body
        words:
          - "Login - Lidarr"
        negative: true

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100fab47881affa84f352733406dc4bc753e2eb692b00caef29414a7330f696a3ba022074b3827e9cdb6153be6ea48e01e41c32aebf219a47df66276657f61194300ce5:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_lidarr-dashboard-unauth-lidarr-dashboard-unauthenticated.yaml`](../../pocs/2025/2025_lidarr-dashboard-unauth-lidarr-dashboard-unauthenticated.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/lidarr-dashboard-unauth.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.9.4
- https://github.com/projectdiscovery/nuclei-templates/releases
- https://github.com/projectdiscovery/nuclei-templates
