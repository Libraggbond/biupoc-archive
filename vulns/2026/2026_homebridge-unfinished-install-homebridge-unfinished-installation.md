---
title: 'homebridge-unfinished-install: Homebridge - Unfinished Installation'
cve: ''
severity: 高危
type: ''
vendor: homebridge
product: homebridge
published: '2026-01-24'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/homebridge-unfinished-install.yaml
biupoc_url: https://poc.biu.life/ti/27ZJwUVWF_8Z7MuxzHCHORcHwfke0fv-JjHUAEC_Vy8IqyiBad4PcBhaWb9SLoYgncVT2XJNqsjKQ3n373ofzowwD2elC8id9g
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/homebridge-unfinished-install.yaml
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/misconfiguration/homebridge-unfinished-install.yaml
---

# homebridge-unfinished-install: Homebridge - Unfinished Installation

> 数据来源：[BiuPoC](https://poc.biu.life/ti/27ZJwUVWF_8Z7MuxzHCHORcHwfke0fv-JjHUAEC_Vy8IqyiBad4PcBhaWb9SLoYgncVT2XJNqsjKQ3n373ofzowwD2elC8id9g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：homebridge
- **收录日期**：2026-01-24
- **PoC 状态**：Public

## 描述

Homebridge instance with incomplete installation detected. The setup wizard is exposed, allowing anyone to create the first admin account and gain full control over the Homebridge instance. This can lead to unauthorized access to smart home devices and potential network compromise.

## PoC

```yaml
id: homebridge-unfinished-install

info:
  name: Homebridge - Unfinished Installation
  author: theamanrawat
  severity: high
  description: |
    Homebridge instance with incomplete installation detected. The setup wizard is exposed, allowing anyone to create the first admin account and gain full control over the Homebridge instance. This can lead to unauthorized access to smart home devices and potential network compromise.
  reference:
    - https://homebridge.io/
    - https://github.com/homebridge/homebridge-config-ui-x
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H
    cvss-score: 9.8
    cwe-id: CWE-284
  metadata:
    verified: true
    max-request: 2
    shodan-query: title:"Homebridge"
    fofa-query: title="Homebridge"
  tags: homebridge,misconfig,exposure,iot,smart-home,unauth,vuln

flow: http(1) && http(2)

http:
  - method: GET
    path:
      - "{{BaseURL}}/"

    matchers:
      - type: dsl
        dsl:
          - 'status_code == 200'
          - 'contains(body, "<title>Homebridge")'
        condition: and
        internal: true

  - method: GET
    path:
      - "{{BaseURL}}/api/auth/settings"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - '"setupWizardComplete":false'

      - type: word
        part: header
        words:
          - "application/json"

      - type: status
        status:
          - 200
# digest: 490a004630440220332b94058e387c6dcf36ac298329e26c28db04d7475d651c2ef94f4f9677f31a02204c1a4367420b4050fc5a19e6169762dc94e12319144aadf8db3b688fb260a81a:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_homebridge-unfinished-install-homebridge-unfinished-installation.yaml`](../../pocs/2026/2026_homebridge-unfinished-install-homebridge-unfinished-installation.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/homebridge-unfinished-install.yaml
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/misconfiguration/homebridge-unfinished-install.yaml
