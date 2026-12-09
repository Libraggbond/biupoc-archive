---
title: 'onlyoffice-installer: OnlyOffice Wizard Page - Exposure'
cve: ''
severity: 高危
type: ''
vendor: onlyoffice
product: onlyoffice-installer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/onlyoffice-installer.yaml
biupoc_url: https://poc.biu.life/ti/a-2h-fSKmokF_6txfnrwuyudBuInn6qqKYuFLFstJUBviXAoL6QZU225f1e1IE9rKXzTdEdUr4QP8VzbjJZPKGLm0AaryvbIlCM
references:
- https://github.com/projectdiscovery/nuclei-templates/releases/tag/v9.8.8
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.8.8
- https://github.com/projectdiscovery/nuclei-templates/tree/main/http/exposed-panels
- https://github.com/dhiyaneshdk
- https://github.com/projectdiscovery/nuclei-templates
---

# onlyoffice-installer: OnlyOffice Wizard Page - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/a-2h-fSKmokF_6txfnrwuyudBuInn6qqKYuFLFstJUBviXAoL6QZU225f1e1IE9rKXzTdEdUr4QP8VzbjJZPKGLm0AaryvbIlCM) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：onlyoffice-installer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Detects exposed OnlyOffice Setup page.

## PoC

```yaml
id: onlyoffice-installer

info:
  name: OnlyOffice Wizard Page - Exposure
  author: DhiyaneshDK
  severity: high
  description: |
    Detects exposed OnlyOffice Setup page.
  reference:
    - https://www.onlyoffice.com/
  classification:
    cpe: cpe:2.3:a:onlyoffice:onlyoffice:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: onlyoffice
    product: onlyoffice
    shodan-query: html:"Portal Setup"
  tags: misconfig,install,exposure,onlyoffice,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/Wizard.aspx"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "Portal Setup"
          - "onlyoffice"
        condition: and

      - type: status
        status:
          - 200
# digest: 4a0a004730450221009182f5569573afab1ef490560213eb5533bf8593fc1104af9b8bc1368af25a220220055b90b00efd86dcd0ad214682b13994486b48c2fdf8dbaf1d25ca988f8e9e19:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_onlyoffice-installer-onlyoffice-wizard-page-exposure.yaml`](../../pocs/2025/2025_onlyoffice-installer-onlyoffice-wizard-page-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/onlyoffice-installer.yaml
- https://github.com/projectdiscovery/nuclei-templates/releases/tag/v9.8.8
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.8.8
- https://github.com/projectdiscovery/nuclei-templates/tree/main/http/exposed-panels
- https://github.com/dhiyaneshdk
- https://github.com/projectdiscovery/nuclei-templates
