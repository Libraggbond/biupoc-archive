---
title: 'totolink-installer: TOTOLINK Installer - Exposure'
cve: ''
severity: 高危
type: ''
vendor: totolink
product: totolinkinstaller
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/totolink-installer.yaml
biupoc_url: https://poc.biu.life/ti/5_KGb24eN-qoMoHl7oxbvZs9vgjnWgPEBoCYIsJGi3fpBrdV748d54cfPm82GnHK2IorVoubhOH47zGWVT7JEqiQoA
references:
- https://pentest-tools.com/vulnerabilities-exploits/totolink-installer-exposure_27312
- https://s4e.io/tools/totolink-exposure-detection-scanner
- https://unit42.paloaltonetworks.com/totolink-x6000r-vulnerabilities/
- https://www.securityweek.com/vulnerability-in-totolink-range-extender-allows-device-takeover/
---

# totolink-installer: TOTOLINK Installer - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/5_KGb24eN-qoMoHl7oxbvZs9vgjnWgPEBoCYIsJGi3fpBrdV748d54cfPm82GnHK2IorVoubhOH47zGWVT7JEqiQoA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：totolinkinstaller
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Detects the presence of TOTOLINK router setup pages at /wizardset.htm and /easy_setup.htm.

## PoC

```yaml
id: totolink-installer

info:
  name: TOTOLINK Installer - Exposure
  author: ritikchaddha
  severity: high
  description: |
    Detects the presence of TOTOLINK router setup pages at /wizardset.htm and /easy_setup.htm.
  metadata:
    verified: true
    product: TOTOLINK
    shodan-query: title:"TOTOLINK"
    fofa-query: title="TOTOLINK"
  tags: totolink,router,setup,exposure,installer,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/wizardset.htm"
      - "{{BaseURL}}/easy_setup.htm"

    stop-at-first-match: true
    matchers:
      - type: dsl
        dsl:
          - 'status_code==200'
          - 'contains(tolower(body), "totolink")'
          - 'contains_any(body, "SRC=\"easy_setup.htm", "value=\"Advanced Setup", "show_wapi_settings")'
        condition: and
# digest: 4a0a00473045022100c090a10f84162a8f09ae208c5d05fbc425aa6a03e762fb65e806b377e76b251f022049ba03f06c5ad7ef6d1f52419c865f58a718bae386c7376edfbda722c2e4f6ff:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_totolink-installer-totolink-installer-exposure.yaml`](../../pocs/2025/2025_totolink-installer-totolink-installer-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/totolink-installer.yaml
- https://pentest-tools.com/vulnerabilities-exploits/totolink-installer-exposure_27312
- https://s4e.io/tools/totolink-exposure-detection-scanner
- https://unit42.paloaltonetworks.com/totolink-x6000r-vulnerabilities/
- https://www.securityweek.com/vulnerability-in-totolink-range-extender-allows-device-takeover/
