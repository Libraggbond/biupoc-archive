---
title: 'amr-printer-management-unauth: AMR Printer Management Dashboard - Exposure'
cve: ''
severity: 中危
type: ''
vendor: ''
product: amr printer management
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/amr-printer-management-unauth.yaml
biupoc_url: https://poc.biu.life/ti/l6N6UYFB9c9e1k7Sd-nGX5pIaOWe9t695CBZgmTPWBUViqQ_zvWdllsJy2vPGrNU0TJE3zOv901RMEXd1dh2Q2CN8foSOEwNvEQKPa2pUdqQ_kGd2C4
references:
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/misconfiguration/amr-printer-management-unauth.yaml
- https://s4e.io/tools/amr-printer-management-dashboard-exposure-scanner
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/amr-printer-management-unauth.yaml
- https://cve.imfht.com/poc_detail/1443f844e06c179193542094e0aad72981149626
---

# amr-printer-management-unauth: AMR Printer Management Dashboard - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/l6N6UYFB9c9e1k7Sd-nGX5pIaOWe9t695CBZgmTPWBUViqQ_zvWdllsJy2vPGrNU0TJE3zOv901RMEXd1dh2Q2CN8foSOEwNvEQKPa2pUdqQ_kGd2C4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：amr printer management
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Unauthorized access to the AMR Printer Management dashboard was possible, potentially exposing sensitive printer configuration and management interfaces without proper authentication.

## PoC

```yaml
id: amr-printer-management-unauth

info:
  name: AMR Printer Management Dashboard - Exposure
  author: ritikchaddha
  severity: medium
  description: |
    Unauthorized access to the AMR Printer Management dashboard was possible, potentially exposing sensitive printer configuration and management interfaces without proper authentication.
  metadata:
    max-request: 1
    verified: true
    shodan-query: title:"AMR Printer Management"
    fofa-query: title="AMR Printer Management"
  tags: network,iot,printer,misconfig,unauth,intrusive,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"
      - "{{BaseURL}}/amr"

    stop-at-first-match: true
    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "AMR Printer Management"
          - "<span>Basic Setup"
          - "<span>Log"
        condition: and

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100cd2742b23f0727ddf71914d388416555a0bb09b155fe67aa815f3627c9721dea02206800b7427181f7287ca22ff1a45847c6ed87212c294e4993fe95d3fa532a21b2:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_amr-printer-management-unauth-amr-printer-management-dashboard-exposure.yaml`](../../pocs/2025/2025_amr-printer-management-unauth-amr-printer-management-dashboard-exposure.yaml)


## 参考链接

- https://github.com/runZeroInc/nuclei-templates/blob/main/http/misconfiguration/amr-printer-management-unauth.yaml
- https://s4e.io/tools/amr-printer-management-dashboard-exposure-scanner
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/amr-printer-management-unauth.yaml
- https://cve.imfht.com/poc_detail/1443f844e06c179193542094e0aad72981149626
