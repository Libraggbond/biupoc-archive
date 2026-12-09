---
title: 'prowlarr-dashboard-unauth: Prowlarr Dashboard - Unauthenticated'
cve: ''
severity: 中危
type: ''
vendor: ''
product: Prowlarr
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/prowlarr-dashboard-unauth.yaml
biupoc_url: https://poc.biu.life/ti/snxNDncPWN7oUBp6YvYGI0KG20A-K4678FrOvzPNm-u-c514dWu6oRVlRlRiTp5ixlPjG6kLqn3Aj3GUEX9quO5lZh05AHRq
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/prowlarr-dashboard-unauth.yaml
- https://s4e.io/tools/prowlarr-security-misconfiguration-scanner
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.9.4
- https://wiki.servarr.com/prowlarr/faq
- https://github.com/Prowlarr/Prowlarr/issues/1265
---

# prowlarr-dashboard-unauth: Prowlarr Dashboard - Unauthenticated

> 数据来源：[BiuPoC](https://poc.biu.life/ti/snxNDncPWN7oUBp6YvYGI0KG20A-K4678FrOvzPNm-u-c514dWu6oRVlRlRiTp5ixlPjG6kLqn3Aj3GUEX9quO5lZh05AHRq) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Prowlarr
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Exposure of Prowlarr dashboard which can lead to sensitive information disclosure.

## PoC

```yaml
id: prowlarr-dashboard-unauth

info:
  name: Prowlarr Dashboard - Unauthenticated
  author: ProjectDiscoveryAI
  severity: medium
  description: |
    Exposure of Prowlarr dashboard which can lead to sensitive information disclosure.
  metadata:
    verified: true
    max-request: 1
    shodan-query: html:"<title>prowlarr</title>"
  tags: prowlarr,dashboard,unauth,misconfig,vuln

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
          - "<title>Prowlarr</title>"

      - type: word
        part: body
        words:
          - "Login - Prowlarr"
        negative: true

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100ac7dbf674b6da85ec75b7b3da168d3987a77003d99e15ccbaa8df9e39f3ff2b602206c4474afc68af1ecf122df3757453382c34dc2581a3bcfbc874758457b56bbb6:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_prowlarr-dashboard-unauth-prowlarr-dashboard-unauthenticated.yaml`](../../pocs/2025/2025_prowlarr-dashboard-unauth-prowlarr-dashboard-unauthenticated.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/prowlarr-dashboard-unauth.yaml
- https://s4e.io/tools/prowlarr-security-misconfiguration-scanner
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.9.4
- https://wiki.servarr.com/prowlarr/faq
- https://github.com/Prowlarr/Prowlarr/issues/1265
