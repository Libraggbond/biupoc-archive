---
title: 'geniusocean-installer: GeniusOcean Installer Exposure'
cve: ''
severity: 高危
type: ''
vendor: ''
product: geniusocean installer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/geniusocean-installer.yaml
biupoc_url: https://poc.biu.life/ti/wKe3D_FTl_zCdO4Hm_wkb2WCndy58pG9BAppRtBzRmNewzepQBrCpanKovZwyTlTZ1F3B-j9yQnnL5dl8vlgQ-w
references:
- https://s4e.io/tools/geniusocean-web-installer-scanner
- https://www.redpacketsecurity.com/shodan-dorks-dorks-for-shodan-a-powerful-tool-used-to-search-for-internet-connected-devices/
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/geniusocean-installer.yaml
- https://geniusocean.com/
- https://fluxeassets.com/install2/
- https://github.com/nullfuzz-pentest/shodan-dorks/blob/main/README.md
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.2.6
---

# geniusocean-installer: GeniusOcean Installer Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/wKe3D_FTl_zCdO4Hm_wkb2WCndy58pG9BAppRtBzRmNewzepQBrCpanKovZwyTlTZ1F3B-j9yQnnL5dl8vlgQ-w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：geniusocean installer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

GeniusOcean is susceptible to the Installation page exposure due to misconfiguration.

## PoC

```yaml
id: geniusocean-installer

info:
  name: GeniusOcean Installer Exposure
  author: DhiyaneshDk
  severity: high
  description: GeniusOcean is susceptible to the Installation page exposure due to misconfiguration.
  metadata:
    verified: true
    max-request: 1
    shodan-query: html:"GeniusOcean Installer"
  tags: misconfig,geniusocean,install,exposure,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/install/?step=1'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - 'GeniusOcean - Script Installer'
          - 'GeniusOcean Installer'
        condition: and

      - type: word
        part: header
        words:
          - 'text/html'

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100bba9a1516028a5d505c6b7647a9c40f86ef53bf741c80b57243ed2e89b72f8e40220139abe1e4ec504e4a1914805c735f333b9c7d3cc450bd07228d060ba274f0ffc:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_geniusocean-installer-geniusocean-installer-exposure.yaml`](../../pocs/2025/2025_geniusocean-installer-geniusocean-installer-exposure.yaml)


## 参考链接

- https://s4e.io/tools/geniusocean-web-installer-scanner
- https://www.redpacketsecurity.com/shodan-dorks-dorks-for-shodan-a-powerful-tool-used-to-search-for-internet-connected-devices/
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/geniusocean-installer.yaml
- https://geniusocean.com/
- https://fluxeassets.com/install2/
- https://github.com/nullfuzz-pentest/shodan-dorks/blob/main/README.md
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.2.6
