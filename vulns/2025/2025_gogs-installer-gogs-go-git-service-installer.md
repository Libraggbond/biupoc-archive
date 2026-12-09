---
title: 'gogs-installer: Gogs (Go Git Service) - Installer'
cve: ''
severity: 高危
type: ''
vendor: gogs
product: Gogs
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/gogs-installer.yaml
biupoc_url: https://poc.biu.life/ti/X-fvziImLYZ17Qjbz27P45z9kItf8JAbZtjmuAa0U-cFuXrw_uqaUtmX8c39rYd0Mci_fSiR2n9K3Ah_NfLD4rQ
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/gogs-installer.yaml
- https://gogs.io/getting-started/installation
- https://github.com/gogs/gogs
- https://dl.gogs.io
- https://github.com/gogs/gogs/releases
- https://snapcraft.io/gogs
- https://gogs.io/
---

# gogs-installer: Gogs (Go Git Service) - Installer

> 数据来源：[BiuPoC](https://poc.biu.life/ti/X-fvziImLYZ17Qjbz27P45z9kItf8JAbZtjmuAa0U-cFuXrw_uqaUtmX8c39rYd0Mci_fSiR2n9K3Ah_NfLD4rQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Gogs
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Go Git Service installer panel was detected.

## PoC

```yaml
id: gogs-installer

info:
  name: Gogs (Go Git Service) - Installer
  author: dhiyaneshDk
  severity: critical
  description: Go Git Service installer panel was detected.
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:H/A:H
    cvss-score: 9.4
    cwe-id: CWE-284
    cpe: cpe:2.3:a:gogs:gogs:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    shodan-query: http.title:"Installation - Gogs"
    product: gogs
    vendor: gogs
  tags: misconfig,exposure,gogs,install,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/install'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "General Settings"
          - "Database Settings"
        condition: and

      - type: status
        status:
          - 200
# digest: 4a0a004730450220119eb63653450dee54ad863f460babe4616f9dccb640e760c0ab5b2be528488a022100fc78ac70f97a2036aa67684f20ff2b9817e44ce31e0a167b15aaec427e00fbb2:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gogs-installer-gogs-go-git-service-installer.yaml`](../../pocs/2025/2025_gogs-installer-gogs-go-git-service-installer.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/gogs-installer.yaml
- https://gogs.io/getting-started/installation
- https://github.com/gogs/gogs
- https://dl.gogs.io
- https://github.com/gogs/gogs/releases
- https://snapcraft.io/gogs
- https://gogs.io/
