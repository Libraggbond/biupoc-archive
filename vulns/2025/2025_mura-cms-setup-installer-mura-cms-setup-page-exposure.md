---
title: 'mura-cms-setup-installer: Mura CMS Setup Page - Exposure'
cve: ''
severity: 高危
type: ''
vendor: murasoftware
product: mura cms setup installer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/mura-cms-setup-installer.yaml
biupoc_url: https://poc.biu.life/ti/ODIp6-YNY_64tvBtJgFR9e3G7vY44JB4VyYbOPryGKEzTcWnlAtbeMzSCwkemeJmcsjil58IkZOivEUMp3LRXUJrr5LTJft-hgcKRw
references:
- https://github.com/projectdiscovery/nuclei-templates
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.8.8
- https://s4e.io/tools/mura-cms-setup-page-exposure-scanner
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/other/mura-cms-setup-installer.yaml
---

# mura-cms-setup-installer: Mura CMS Setup Page - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ODIp6-YNY_64tvBtJgFR9e3G7vY44JB4VyYbOPryGKEzTcWnlAtbeMzSCwkemeJmcsjil58IkZOivEUMp3LRXUJrr5LTJft-hgcKRw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：mura cms setup installer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Detects exposed Mura CMS Setup page.

## PoC

```yaml
id: mura-cms-setup-installer

info:
  name: Mura CMS Setup Page - Exposure
  author: DhiyaneshDK
  severity: high
  description: |
    Detects exposed Mura CMS Setup page.
  reference:
    - https://www.murasoftware.com/mura-cms/
  classification:
    cpe: cpe:2.3:a:murasoftware:mura_cms:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: murasoftware
    product: mura_cms
    fofa-query: body="Mura CMS - Setup"
  tags: misconfig,install,exposure,mura-cms,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "Mura CMS - Setup"

      - type: status
        status:
          - 200
# digest: 4a0a00473045022053bef74dcab16338e3e7635663354bb86235e5cf5664ff8f7e67d6700ddb33f702210098969d2058fa95a70c5fab8ae466ff111f3a6a013b430cf2a9b5817cb040eefb:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_mura-cms-setup-installer-mura-cms-setup-page-exposure.yaml`](../../pocs/2025/2025_mura-cms-setup-installer-mura-cms-setup-page-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/mura-cms-setup-installer.yaml
- https://github.com/projectdiscovery/nuclei-templates
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.8.8
- https://s4e.io/tools/mura-cms-setup-page-exposure-scanner
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/other/mura-cms-setup-installer.yaml
