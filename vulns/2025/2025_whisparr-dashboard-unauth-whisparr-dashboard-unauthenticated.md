---
title: 'whisparr-dashboard-unauth: Whisparr Dashboard - Unauthenticated'
cve: ''
severity: 中危
type: ''
vendor: ''
product: Whisparr Dashboard
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/whisparr-dashboard-unauth.yaml
biupoc_url: https://poc.biu.life/ti/87Ix8nvuVUKnu0Ga0NQvPKZoYwk-Uv4IpTnSky-eRGTMMSj1qNX0LCDuPygtT14HKG2OL5jwfoUvyjR7hJOwVrj6PaO3POur
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/whisparr-dashboard-unauth.yaml
- https://s4e.io/tools/whisparr-dashboard-unauth-dashboard-scanner
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.9.4
---

# whisparr-dashboard-unauth: Whisparr Dashboard - Unauthenticated

> 数据来源：[BiuPoC](https://poc.biu.life/ti/87Ix8nvuVUKnu0Ga0NQvPKZoYwk-Uv4IpTnSky-eRGTMMSj1qNX0LCDuPygtT14HKG2OL5jwfoUvyjR7hJOwVrj6PaO3POur) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Whisparr Dashboard
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Exposure of Whisparr dashboard which can lead to sensitive information disclosure.

## PoC

```yaml
id: whisparr-dashboard-unauth

info:
  name: Whisparr Dashboard - Unauthenticated
  author: ProjectDiscoveryAI
  severity: medium
  description: |
    Exposure of Whisparr dashboard which can lead to sensitive information disclosure.
  metadata:
    verified: true
    max-request: 1
    shodan-query: html:"Whisparr"
  tags: whisparr,dashboard,unauth,misconfig,vuln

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
          - "<title>Whisparr</title>"

      - type: word
        part: body
        words:
          - "Login - Whisparr"
        negative: true

      - type: status
        status:
          - 200
# digest: 4a0a00473045022023c26cac4aaeb73b4891ac54e8095b6f7c38905fc6aa8d70cdfb4978d7d376de022100d8b067d1703f258d038a0e2095cd92481a0233490a230be3a62a20e215ee61f8:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_whisparr-dashboard-unauth-whisparr-dashboard-unauthenticated.yaml`](../../pocs/2025/2025_whisparr-dashboard-unauth-whisparr-dashboard-unauthenticated.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/whisparr-dashboard-unauth.yaml
- https://s4e.io/tools/whisparr-dashboard-unauth-dashboard-scanner
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.9.4
