---
title: 'radarr-dashboard-unauth: Radarr Dashboard - Unauthenticated'
cve: ''
severity: 中危
type: ''
vendor: ''
product: Radarr Dashboard
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/radarr-dashboard-unauth.yaml
biupoc_url: https://poc.biu.life/ti/XXcbCNfRx2bdq3rH2_THn1VHgo_XmLd3hmFBYhGc3bJocPrgR4DwNvg_OpZGdmliJ4RUd_zn6F-c3BbJQhiFT02MjWztQw
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/radarr-dashboard-unauth.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.9.4
---

# radarr-dashboard-unauth: Radarr Dashboard - Unauthenticated

> 数据来源：[BiuPoC](https://poc.biu.life/ti/XXcbCNfRx2bdq3rH2_THn1VHgo_XmLd3hmFBYhGc3bJocPrgR4DwNvg_OpZGdmliJ4RUd_zn6F-c3BbJQhiFT02MjWztQw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Radarr Dashboard
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Exposure of Radarr dashboard which can lead to sensitive information disclosure.

## PoC

```yaml
id: radarr-dashboard-unauth

info:
  name: Radarr Dashboard - Unauthenticated
  author: ProjectDiscoveryAI
  severity: medium
  description: |
    Exposure of Radarr dashboard which can lead to sensitive information disclosure.
  metadata:
    verified: true
    max-request: 1
    shodan-query: html:"radarr"
  tags: radarr,dashboard,unauth,misconfig,vuln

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
          - "<title>Radarr</title>"

      - type: word
        part: body
        words:
          - "Login - Radarr"
        negative: true

      - type: status
        status:
          - 200
# digest: 490a00463044022066e1793e1f73e3136be028445fb404962deb5ff4da50e3c450ecbd07ba98af23022024edd882188f0afd7759f9504ed33e9ddd7a8bd3c298fc8768d85bcef97c9cb8:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_radarr-dashboard-unauth-radarr-dashboard-unauthenticated.yaml`](../../pocs/2025/2025_radarr-dashboard-unauth-radarr-dashboard-unauthenticated.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/radarr-dashboard-unauth.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.9.4
