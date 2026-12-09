---
title: 'ibarn-installer: iBarn Installer - Exposure'
cve: ''
severity: 高危
type: ''
vendor: ''
product: iBarn Installer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/ibarn-installer.yaml
biupoc_url: https://poc.biu.life/ti/2_oYQw4CTJ42OLZ1EWNrAA9gJeBJEBEC5zIzlB69-EbJDr1ztu6jM0abP8M1NVaiD5NPhkHn1_k9tFQ
references:
- https://s4e.io/tools/ibarn-installer-exposure-scanner
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.6
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/other/ibarn-installer.yaml
- https://github.com/zhimengzhe/iBarn
---

# ibarn-installer: iBarn Installer - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/2_oYQw4CTJ42OLZ1EWNrAA9gJeBJEBEC5zIzlB69-EbJDr1ztu6jM0abP8M1NVaiD5NPhkHn1_k9tFQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：iBarn Installer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Detects the exposure of the iBarn installer page, which could allow unauthorized setup or reinstallation of the application.

## PoC

```yaml
id: ibarn-installer

info:
  name: iBarn Installer - Exposure
  author: ritikchaddha
  severity: high
  description: |
    Detects the exposure of the iBarn installer page, which could allow unauthorized setup or reinstallation of the application.
  metadata:
    verified: true
    max-request: 1
    product: ibarn
    shodan-query: title:"iBarn"
    fofa-query: title="iBarn"
  tags: ibarn,installer,exposure,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "iBarn"
          - "install()"
        condition: and

      - type: status
        status:
          - 200
# digest: 4a0a00473045022006eadcafd4b908e1283263d2e538a4a9d3cc4a4997e1897088a13eae8e51fb4a022100ade58dea6e9ba3e189f37fdd3a3fd8302d87a247e5196b125f39132b50cda1b8:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_ibarn-installer-ibarn-installer-exposure.yaml`](../../pocs/2025/2025_ibarn-installer-ibarn-installer-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/ibarn-installer.yaml
- https://s4e.io/tools/ibarn-installer-exposure-scanner
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.6
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/other/ibarn-installer.yaml
- https://github.com/zhimengzhe/iBarn
