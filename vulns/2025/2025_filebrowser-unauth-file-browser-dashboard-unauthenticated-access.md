---
title: 'filebrowser-unauth: File Browser Dashboard - Unauthenticated Access'
cve: ''
severity: 中危
type: ''
vendor: filebrowser
product: File Browser Dashboard
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/filebrowser-unauth.yaml
biupoc_url: https://poc.biu.life/ti/ihJS2IX1VwvNVxOCqAxp68BcuPdoaioxhPu_KgS2kmkKzxPvNQ1hCgAoC7RYNf1cMcDetQM_0_v2VH2VgmKBbnZoTBiaPUvZ57atydn2A9-57A
references:
- https://s4e.io/tools/file-browser-dashboard-unauthenticated-access-scanner
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/filebrowser-unauth.yaml
- https://hub.docker.com/r/vuknf/filebrowser-unauth
- https://github.com/filebrowser/filebrowser/issues/3637
- https://filebrowser.org/authentication.html
- https://www.sentinelone.com/vulnerability-database/cve-2026-32760/
- https://github.com/advisories/GHSA-68j5-4m99-w9w9
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.6.5
---

# filebrowser-unauth: File Browser Dashboard - Unauthenticated Access

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ihJS2IX1VwvNVxOCqAxp68BcuPdoaioxhPu_KgS2kmkKzxPvNQ1hCgAoC7RYNf1cMcDetQM_0_v2VH2VgmKBbnZoTBiaPUvZ57atydn2A9-57A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：File Browser Dashboard
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

File Browser dashboard is exposed.

## PoC

```yaml
id: filebrowser-unauth

info:
  name: File Browser Dashboard - Unauthenticated Access
  author: ritikchaddha
  severity: medium
  description: File Browser dashboard is exposed.
  reference:
    - https://filebrowser.org/
  metadata:
    verified: true
    max-request: 2
    shodan-query: http.favicon.hash:1052926265
    product: filebrowser
    vendor: filebrowser
    fofa-query: icon_hash=1052926265
  tags: misconfig,filebrowser,unauth,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"
      - "{{BaseURL}}/login"

    stop-at-first-match: true
    host-redirects: true
    max-redirects: 2

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - 'File Browser</title>'
          - 'window.FileBrowser'
        condition: or

      - type: word
        part: body
        words:
          - 'LoginPage":false'
          - '"NoAuth":true'
        condition: and
# digest: 490a00463044022000bd94fe24d397b7676d384916bd36954137c26bdb95887068b49a014e926587022076cb33a28ac915b4d7a7825d770d19a2314113ed558ec68ffb2a883ff11f4915:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_filebrowser-unauth-file-browser-dashboard-unauthenticated-access.yaml`](../../pocs/2025/2025_filebrowser-unauth-file-browser-dashboard-unauthenticated-access.yaml)


## 参考链接

- https://s4e.io/tools/file-browser-dashboard-unauthenticated-access-scanner
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/filebrowser-unauth.yaml
- https://hub.docker.com/r/vuknf/filebrowser-unauth
- https://github.com/filebrowser/filebrowser/issues/3637
- https://filebrowser.org/authentication.html
- https://www.sentinelone.com/vulnerability-database/cve-2026-32760/
- https://github.com/advisories/GHSA-68j5-4m99-w9w9
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.6.5
