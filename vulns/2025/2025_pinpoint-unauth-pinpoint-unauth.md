---
title: 'pinpoint-unauth: PinPoint Unauth'
cve: ''
severity: 高危
type: ''
vendor: ''
product: PinPoint
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/pinpoint-unauth.yaml
biupoc_url: https://poc.biu.life/ti/5iBYJf6nkVJRkpPuGddDv1KC2S9vQWtfd_jmCsyn474D9fimSvi5rB1aSPs4MP3uugs
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/pinpoint-unauth.yaml
- https://github.com/CharanRayudu/Custom-Nuclei-Templates/blob/main/pinpoint-unauth.yaml
- https://github.com/emadshanab/Custom-Nuclei-Templates-1/blob/main/pinpoint-unauth.yaml
- https://s4e.io/tools/pinpoint-unauth-access-scanner
- https://github.com/Elsfa7-110/kenzer-templates
- https://github.com/0xmaximus/final_freaking_nuclei_templates/blob/main/bugs.txt
---

# pinpoint-unauth: PinPoint Unauth

> 数据来源：[BiuPoC](https://poc.biu.life/ti/5iBYJf6nkVJRkpPuGddDv1KC2S9vQWtfd_jmCsyn474D9fimSvi5rB1aSPs4MP3uugs) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：PinPoint
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

PinPoint is exposed.

## PoC

```yaml
id: pinpoint-unauth

info:
  name: PinPoint Unauth
  author: dhiyaneshDk
  severity: high
  description: PinPoint is exposed.
  reference:
    - https://github.com/pinpoint-apm/pinpoint
  metadata:
    max-request: 1
  tags: pippoint,unauth,misconfig,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/applications.pinpoint'

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "applicationName"
          - "serviceType"
        condition: and
        part: body

      - type: word
        words:
          - "application/json"
        part: header

      - type: status
        status:
          - 200
# digest: 490a00463044022035fe6e475d62c09ce9e6c636ccb04d17bc4e2a062571d46699ea5af63be9010402204be0260c15a07b2a9d169cc35ebc8bc296591334ac1e857b6c22ae52730e6521:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_pinpoint-unauth-pinpoint-unauth.yaml`](../../pocs/2025/2025_pinpoint-unauth-pinpoint-unauth.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/pinpoint-unauth.yaml
- https://github.com/CharanRayudu/Custom-Nuclei-Templates/blob/main/pinpoint-unauth.yaml
- https://github.com/emadshanab/Custom-Nuclei-Templates-1/blob/main/pinpoint-unauth.yaml
- https://s4e.io/tools/pinpoint-unauth-access-scanner
- https://github.com/Elsfa7-110/kenzer-templates
- https://github.com/0xmaximus/final_freaking_nuclei_templates/blob/main/bugs.txt
