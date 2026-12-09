---
title: 'sabnzbd-installer: SABnzbd Quick-Start Wizard - Exposure'
cve: ''
severity: 高危
type: ''
vendor: sabnzbd
product: sabnzbd
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/sabnzbd-installer.yaml
biupoc_url: https://poc.biu.life/ti/6kOHn0z1vV2Z0j8VBScEKfSheYAxf_5oLVh_5TMxgIpJjUuEkrTmmqR_mxxmifs7ZHCouZILVhMMI1EE-9IG4GFS3aXpXLphV9r0yv_Q
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/sabnzbd/sabnzbd-unauth-access.yaml
- https://sabnzbd.org/wiki/introduction/quick-setup
- https://sabnzbd.org/wiki/installation/install-windows
- https://sabnzbd.org/downloads
- https://www.scribd.com/document/750003702/nykaa
- https://projectdiscovery.io/blog/nuclei-templates-april-2026
- https://sabnzbd.org/
---

# sabnzbd-installer: SABnzbd Quick-Start Wizard - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/6kOHn0z1vV2Z0j8VBScEKfSheYAxf_5oLVh_5TMxgIpJjUuEkrTmmqR_mxxmifs7ZHCouZILVhMMI1EE-9IG4GFS3aXpXLphV9r0yv_Q) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：sabnzbd
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Default installation wizard page of SABnzbd was discovered.

## PoC

```yaml
id: sabnzbd-installer

info:
  name: SABnzbd Quick-Start Wizard - Exposure
  author: DhiyaneshDk
  severity: high
  description: |
    Default installation wizard page of SABnzbd was discovered.
  reference:
    - https://www.sabnzbd.org/
  classification:
    cpe: cpe:2.3:a:sabnzbd:sabnzbd:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 2
    vendor: sabnzbd
    product: sabnzbd
    shodan-query: html:"SABnzbd Quick-Start Wizard"
    fofa-query: body="SABnzbd Quick-Start Wizard"
  tags: sabnzbd,wizard,installer,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/sabnzbd/wizard/"
      - "{{BaseURL}}/wizard/"

    stop-at-first-match: true

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "SABnzbd Quick-Start Wizard"

      - type: status
        status:
          - 200
# digest: 4b0a00483046022100b1ba28f12184a5d4f540b7fb056d85683e75d3c771c60e5e03701045745db771022100b9715e9558be9ee7797f460f8aa97f5f73bc3121e80c3b785c762ae5e874a117:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_sabnzbd-installer-sabnzbd-quick-start-wizard-exposure.yaml`](../../pocs/2025/2025_sabnzbd-installer-sabnzbd-quick-start-wizard-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/sabnzbd-installer.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/sabnzbd/sabnzbd-unauth-access.yaml
- https://sabnzbd.org/wiki/introduction/quick-setup
- https://sabnzbd.org/wiki/installation/install-windows
- https://sabnzbd.org/downloads
- https://www.scribd.com/document/750003702/nykaa
- https://projectdiscovery.io/blog/nuclei-templates-april-2026
- https://sabnzbd.org/
