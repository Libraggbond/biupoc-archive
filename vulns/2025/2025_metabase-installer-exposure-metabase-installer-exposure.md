---
title: 'metabase-installer-exposure: Metabase Installer - Exposure'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Metabase Installer
published: '2025-12-12'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/metabase-installer-exposure.yaml
biupoc_url: https://poc.biu.life/ti/qxvjjwH8H1-Yj_6WDVjs65hs9936T9MPV8Ya6J0XcwDBQNu5lYSVEB47bnzFqVZqubSNZKsoAfbArqF75BP3nfg
references:
- https://pentest-tools.com/vulnerabilities-exploits/metabase-installer-exposure_28264
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/misconfiguration/installer/metabase-installer-exposure.yaml
- https://github.com/projectdiscovery/nuclei-templates/actions/runs/20011196794
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.6
- https://cve.imfht.com/poc_detail/773eb6e55de33e6bddccc204e35d6f8906cc9845
- https://www.assetnote.io/resources/research/chaining-our-way-to-pre-auth-rce-in-metabase-cve-2023-38646/
- https://www.metabase.com/blog/vulnerability-post-mortem
- https://www.ox.security/blog/3-years-later-cve-2023-38646-still-haunts-thousands-of-metabase-deployments/
---

# metabase-installer-exposure: Metabase Installer - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/qxvjjwH8H1-Yj_6WDVjs65hs9936T9MPV8Ya6J0XcwDBQNu5lYSVEB47bnzFqVZqubSNZKsoAfbArqF75BP3nfg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Metabase Installer
- **收录日期**：2025-12-12
- **PoC 状态**：Public

## 描述

Detected Metabase installer page, allowing unauthorized database setup and configuration.

## PoC

```yaml
id: metabase-installer-exposure

info:
  name: Metabase Installer - Exposure
  author: 0x_Akoko
  severity: high
  description: |
    Detected Metabase installer page, allowing unauthorized database setup and configuration.
  reference:
    - https://www.metabase.com/docs/latest/installation-and-operation/installing-metabase
  metadata:
    verified: true
    max-request: 1
    shodan-query: http.title:"Metabase" http.html:"setup"
    fofa-query: title="Metabase" && body="setup"
    google-dork: intitle:"Metabase" "Let's get started"
  tags: exposure,metabase,installer,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/setup"

    matchers-condition: and
    matchers:
      - type: dsl
        dsl:
          - 'status_code == 200'
          - 'contains(to_lower(body), "<title>metabase</title>")'
          - 'contains_all(body, "\"has-user-setup\":false", "_metabaseBootstrap")'
        condition: and
# digest: 4a0a004730450220604f6d8d390c6b858ec40ab3d457e2940889d471ad85ca593a31f8e2d32e35e6022100837ce6bb307ccb4dcda6b57466a77ffb7a40cebe82568efffef5bf40455ff46d:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_metabase-installer-exposure-metabase-installer-exposure.yaml`](../../pocs/2025/2025_metabase-installer-exposure-metabase-installer-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/metabase-installer-exposure.yaml
- https://pentest-tools.com/vulnerabilities-exploits/metabase-installer-exposure_28264
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/misconfiguration/installer/metabase-installer-exposure.yaml
- https://github.com/projectdiscovery/nuclei-templates/actions/runs/20011196794
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.6
- https://cve.imfht.com/poc_detail/773eb6e55de33e6bddccc204e35d6f8906cc9845
- https://www.assetnote.io/resources/research/chaining-our-way-to-pre-auth-rce-in-metabase-cve-2023-38646/
- https://www.metabase.com/blog/vulnerability-post-mortem
- https://www.ox.security/blog/3-years-later-cve-2023-38646-still-haunts-thousands-of-metabase-deployments/
