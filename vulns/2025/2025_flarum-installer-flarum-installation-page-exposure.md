---
title: 'flarum-installer: Flarum Installation Page - Exposure'
cve: ''
severity: 高危
type: ''
vendor: flarum
product: flarum installer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/flarum-installer.yaml
biupoc_url: https://poc.biu.life/ti/VTK1E0_dxLAFQSeT6XGs_4fMM9CIFQmBjWrmUFp8BSfUlcthUIe-akncbTE-wlsV_Q48vRPOgmkZvJzVVQFNWOgy9Htf
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.8.8
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/other/flarum-installer.yaml
---

# flarum-installer: Flarum Installation Page - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/VTK1E0_dxLAFQSeT6XGs_4fMM9CIFQmBjWrmUFp8BSfUlcthUIe-akncbTE-wlsV_Q48vRPOgmkZvJzVVQFNWOgy9Htf) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：flarum installer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Detects exposed Flarum installation pages which could allow unauthorized access or information disclosure.

## PoC

```yaml
id: flarum-installer

info:
  name: Flarum Installation Page - Exposure
  author: DhiyaneshDK
  severity: high
  description: |
    Detects exposed Flarum installation pages which could allow unauthorized access or information disclosure.
  reference:
    - https://flarum.org/
  classification:
    cpe: cpe:2.3:a:flarum:flarum:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: flarum
    product: flarum
    shodan-query: html:"Install Flarum"
  tags: misconfig,install,exposure,flarum,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "<title>Install Flarum</title>"
          - "Admin Password"
        condition: and

      - type: status
        status:
          - 200
# digest: 490a0046304402205a09f2f9ab14a012dae02937d9c0612ab274f20d703cc9ea5118c88935243b250220606e34495c77585f8cefe6fff918e0265e23c1dba1a50744a600400df6deaad0:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_flarum-installer-flarum-installation-page-exposure.yaml`](../../pocs/2025/2025_flarum-installer-flarum-installation-page-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/flarum-installer.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.8.8
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/other/flarum-installer.yaml
