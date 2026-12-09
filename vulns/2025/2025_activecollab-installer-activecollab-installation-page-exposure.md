---
title: 'activecollab-installer: ActiveCollab Installation Page - Exposure'
cve: ''
severity: 高危
type: ''
vendor: activecollab
product: activecollab
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/activecollab-installer.yaml
biupoc_url: https://poc.biu.life/ti/jjjYkSR8hvdfpykylD6EbqsEJCaOtZbVaD4NBNaoV9g8ur3NP2U_qT2m5FFzbRZfgE5LkiaXBgaUYgNg9_OWSDe0bWpVeaFXR8_cbhfU
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/misc/activecollab-installer.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.8.8
- https://github.com/projectdiscovery/nuclei-templates
- https://activecollab.com/help/books/self-hosted/installation
---

# activecollab-installer: ActiveCollab Installation Page - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/jjjYkSR8hvdfpykylD6EbqsEJCaOtZbVaD4NBNaoV9g8ur3NP2U_qT2m5FFzbRZfgE5LkiaXBgaUYgNg9_OWSDe0bWpVeaFXR8_cbhfU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：activecollab
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Detects exposed ActiveCollab Installation page.

## PoC

```yaml
id: activecollab-installer

info:
  name: ActiveCollab Installation Page - Exposure
  author: DhiyaneshDK
  severity: high
  description: |
    Detects exposed ActiveCollab Installation page.
  reference:
    - https://activecollab.com/
  classification:
    cpe: cpe:2.3:a:activecollab:activecollab:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: activecollab
    product: activecollab
    shodan-query: html:"ActiveCollab Installer"
  tags: misconfig,install,exposure,activecollab,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "ActiveCollab Installer"

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100d530ced89ea8c42b9dd179729b63248a3ff8faabe6d029a838b8009abaea202e0220357756443cf5816da09753b55c634c883dc1a5b0701f7c2262fb811d0b9685fc:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_activecollab-installer-activecollab-installation-page-exposure.yaml`](../../pocs/2025/2025_activecollab-installer-activecollab-installation-page-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/activecollab-installer.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/misc/activecollab-installer.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.8.8
- https://github.com/projectdiscovery/nuclei-templates
- https://activecollab.com/help/books/self-hosted/installation
