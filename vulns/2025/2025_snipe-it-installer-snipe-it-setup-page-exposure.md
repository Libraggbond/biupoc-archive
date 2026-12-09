---
title: 'snipe-it-installer: Snipe-IT Setup Page - Exposure'
cve: ''
severity: 高危
type: ''
vendor: snipeitapp
product: Snipe-IT
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/snipe-it-installer.yaml
biupoc_url: https://poc.biu.life/ti/7K39pm94NUKBVu6RfF8hnfmisQPbgxE77Cgg287WbCU9DYEK_NnLbDLVPEpR3MMDarcNEXH2LmiZAohEYGjyeypkFx4c0l0
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/other/snipe-it-installer.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.8.8
- https://github.com/projectdiscovery/nuclei-templates
---

# snipe-it-installer: Snipe-IT Setup Page - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/7K39pm94NUKBVu6RfF8hnfmisQPbgxE77Cgg287WbCU9DYEK_NnLbDLVPEpR3MMDarcNEXH2LmiZAohEYGjyeypkFx4c0l0) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Snipe-IT
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Detects exposed Snipe-IT Setup page.

## PoC

```yaml
id: snipe-it-installer

info:
  name: Snipe-IT Setup Page - Exposure
  author: DhiyaneshDK
  severity: high
  description: |
    Detects exposed Snipe-IT Setup page.
  reference:
    - https://snipeitapp.com/
  classification:
    cpe: cpe:2.3:a:snipeitapp:snipe-it:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: snipeitapp
    product: snipe-it
    shodan-query: html:"Snipe-IT Setup"
  tags: misconfig,install,exposure,snipe-it,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/setup"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "Snipe-IT Setup"
          - "Create Admin User"
        condition: and

      - type: status
        status:
          - 200
# digest: 490a0046304402204c15abb0333d504ff7d08bcdea71e5fcaec1c30c725e4c65119bed68539576900220616c90bf2336b72d456128477bdd808b310dd56c040c0176a88599c128f64120:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_snipe-it-installer-snipe-it-setup-page-exposure.yaml`](../../pocs/2025/2025_snipe-it-installer-snipe-it-setup-page-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/snipe-it-installer.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/other/snipe-it-installer.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.8.8
- https://github.com/projectdiscovery/nuclei-templates
