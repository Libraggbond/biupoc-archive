---
title: 'call-com-installer: Call.com Setup Page - Exposure'
cve: ''
severity: 高危
type: ''
vendor: cal
product: call com installer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/call-com-installer.yaml
biupoc_url: https://poc.biu.life/ti/KU4Q737MqtucmImXX3SPxytdKYz-qPPwuf1EEKApY-Ub5KBDwu-UNyPU1rP8kYTO5H7plRZ_zJoI2PKyK9cSKGjxplt6Xw
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.8.8
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/other/call-com-installer.yaml
---

# call-com-installer: Call.com Setup Page - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/KU4Q737MqtucmImXX3SPxytdKYz-qPPwuf1EEKApY-Ub5KBDwu-UNyPU1rP8kYTO5H7plRZ_zJoI2PKyK9cSKGjxplt6Xw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：call com installer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Detects exposed Call.com Setup page.

## PoC

```yaml
id: call-com-installer

info:
  name: Call.com Setup Page - Exposure
  author: DhiyaneshDK
  severity: high
  description: |
    Detects exposed Call.com  Setup page.
  reference:
    - https://cal.com/
  classification:
    cpe: cpe:2.3:a:cal:cal.com:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: cal
    product: cal.com
    fofa-query: body="Setup | Cal.com"
  tags: misconfig,install,exposure,cal,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/auth/setup"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "Setup | Cal.com"
          - "Minimum 15 characters long</li>"
        condition: and

      - type: status
        status:
          - 200
# digest: 4b0a00483046022100c30ed6a0b20d066154ea15c0a398cfc95690f1fa61cffae1008bb7f99af3438b022100e27c9690ce7452f2a6d0f8dbdcdae700ac16305e047412266607b7c47856c07b:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_call-com-installer-call-com-setup-page-exposure.yaml`](../../pocs/2025/2025_call-com-installer-call-com-setup-page-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/call-com-installer.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.8.8
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/other/call-com-installer.yaml
