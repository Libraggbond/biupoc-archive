---
title: 'saltbo-zpan-installer: Saltbo/zpan Installer - Exposure'
cve: ''
severity: 高危
type: ''
vendor: saltbo
product: Saltbo zpan installer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/saltbo-zpan-installer.yaml
biupoc_url: https://poc.biu.life/ti/N6fDYCTh0zkyc66eA0EmMM9SFGn_m_JYKyGebI0NSoaDAmuh6zRzbLWrHz9oczB-ecUih0UPUW3-dmRBWT0_vf6acA
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.6
- https://github.com/projectdiscovery/nuclei-templates
- https://github.com/saltbo/zpan
- https://github.com/ritikchaddha
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/saltbo-zpan-installer.yaml
---

# saltbo-zpan-installer: Saltbo/zpan Installer - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/N6fDYCTh0zkyc66eA0EmMM9SFGn_m_JYKyGebI0NSoaDAmuh6zRzbLWrHz9oczB-ecUih0UPUW3-dmRBWT0_vf6acA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Saltbo zpan installer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Detects the exposure of the Saltbo/zpan installer page, which could allow unauthorized setup or reinstallation of the application.

## PoC

```yaml
id: saltbo-zpan-installer

info:
  name: Saltbo/zpan Installer - Exposure
  author: ritikchaddha
  severity: high
  description: |
    Detects the exposure of the Saltbo/zpan installer page, which could allow unauthorized setup or reinstallation of the application.
  reference:
    - https://github.com/saltbo/zpan
  metadata:
    verified: true
    max-request: 2
    product: zpan
    vendor: saltbo
    fofa-query: body="zpan"
  tags: saltbo,zpan,installer,exposure,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/api/system/options/core.email"
      - "{{BaseURL}}/install"

    matchers-condition: and
    matchers:
      - type: word
        part: body_2
        words:
          - "<title>ZPan"

      - type: word
        part: body_1
        words:
          - "system is not initialized"
# digest: 490a0046304402200fe67fc6047d95a2a655ce53eb6798aa8d6209cccbb5167e19b9c7824d64cb0e02202acea0567ab300516b89b446f77ce5434d3195e53899362b1f17e21e29542661:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_saltbo-zpan-installer-saltbo-zpan-installer-exposure.yaml`](../../pocs/2025/2025_saltbo-zpan-installer-saltbo-zpan-installer-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/saltbo-zpan-installer.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.6
- https://github.com/projectdiscovery/nuclei-templates
- https://github.com/saltbo/zpan
- https://github.com/ritikchaddha
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/saltbo-zpan-installer.yaml
