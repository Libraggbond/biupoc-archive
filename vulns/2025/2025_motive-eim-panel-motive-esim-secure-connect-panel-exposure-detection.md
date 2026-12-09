---
title: 'motive-eim-panel: Motive eSIM Secure Connect Panel - Exposure Detection'
cve: ''
severity: 高危
type: ''
vendor: motive_software_solutions
product: Motive eSIM Secure Connect Panel
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposed-panels/motive-eim-panel.yaml
biupoc_url: https://poc.biu.life/ti/aC9O6PXLfRBbldPn_gKG9j1r2-5b9GuONRqlKTojmW-u7HHGrOYqmydecoEJiGZO5DItyBD6O3GiYowzN21HWPmRI9M3RmnrOWtOSSx8PP0u5YntuZg
references:
- https://pentest-tools.com/vulnerabilities-exploits/motive-esim-secure-connect-panel-exposure_27291
- https://cve.imfht.com/poc_detail/ed7975b47b0d0da7d15baf8fbe17020ab01c6301?lang=en
- https://github.com/projectdiscovery/nuclei-templates/issues/12366
- https://motive.com/eim
- https://motive.com/datasheet/sim
---

# motive-eim-panel: Motive eSIM Secure Connect Panel - Exposure Detection

> 数据来源：[BiuPoC](https://poc.biu.life/ti/aC9O6PXLfRBbldPn_gKG9j1r2-5b9GuONRqlKTojmW-u7HHGrOYqmydecoEJiGZO5DItyBD6O3GiYowzN21HWPmRI9M3RmnrOWtOSSx8PP0u5YntuZg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Motive eSIM Secure Connect Panel
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Detects exposed Motive eSIM Secure Connect (EIM) panels used for managing eSIM/iSIM provisioning. Public access to these interfaces may allow attackers to view or interact with sensitive operations such as EID management and bulk provisioning, leading to information disclosure or unauthorized control over IoT/mobile connectivity services.

## PoC

```yaml
id: motive-eim-panel

info:
  name: Motive eSIM Secure Connect Panel - Exposure Detection
  author: miguelse
  severity: high
  description: |
    Detects exposed Motive eSIM Secure Connect (EIM) panels used for managing eSIM/iSIM provisioning. Public access to these interfaces may allow attackers to view or interact with sensitive operations such as EID management and bulk provisioning, leading to information disclosure or unauthorized control over IoT/mobile connectivity services.
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:L/A:L
    cvss-score: 8.6
    cwe-id: CWE-200
  reference:
    - https://motive.com/eim
  metadata:
    verified: true
    max-request: 1
    vendor: motive_software_solutions
    product: motive_esim
    google-query:
      - inurl:"bulk-profile-operation"
      - inurl:"eid-management"
      - inurl:"eid-management-new"
  tags: panel,motive,eim,esim,iot,discovery

http:
  - method: GET
    path:
      - '{{BaseURL}}/eIMConfiguration'
      - '{{BaseURL}}/eid-management'
      - '{{BaseURL}}/eid-management-new'
      - '{{BaseURL}}/bulk-profile-operation'

    stop-at-first-match: true
    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - <title>EIM</title>

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100bbff50360ea085be760567f3f0e96d2c1a003eae8aef4479681342bad88bb6db02200a2222ae37e8748790d8d0508801df4d0af70e77eea8c690d55d59b06fdcd7c1:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_motive-eim-panel-motive-esim-secure-connect-panel-exposure-detection.yaml`](../../pocs/2025/2025_motive-eim-panel-motive-esim-secure-connect-panel-exposure-detection.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposed-panels/motive-eim-panel.yaml
- https://pentest-tools.com/vulnerabilities-exploits/motive-esim-secure-connect-panel-exposure_27291
- https://cve.imfht.com/poc_detail/ed7975b47b0d0da7d15baf8fbe17020ab01c6301?lang=en
- https://github.com/projectdiscovery/nuclei-templates/issues/12366
- https://motive.com/eim
- https://motive.com/datasheet/sim
