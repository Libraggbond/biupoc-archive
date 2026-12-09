---
title: 'cube-105-install: Cube-105 - Exposed Installation'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Cube 105
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/cube-105-install.yaml
biupoc_url: https://poc.biu.life/ti/LnWz9tL_eW_4MbhPZftPxUQk3DlvdcLtAbecwEgWOzpdhB1I906b1QF5t6FrMHf2aDV-6HoZBkNPh6Tvk5jO
references:
- https://www.scribd.com/document/750003702/nykaa
- https://mygit.osfipin.com/release/128888642
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/cube-105-install.yaml
---

# cube-105-install: Cube-105 - Exposed Installation

> 数据来源：[BiuPoC](https://poc.biu.life/ti/LnWz9tL_eW_4MbhPZftPxUQk3DlvdcLtAbecwEgWOzpdhB1I906b1QF5t6FrMHf2aDV-6HoZBkNPh6Tvk5jO) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Cube 105
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Cube-105 is susceptible to the Installation page exposure due to misconfiguration.

## PoC

```yaml
id: cube-105-install

info:
  name: Cube-105 - Exposed Installation
  author: ritikchaddha
  severity: high
  description: Cube-105 is susceptible to the Installation page exposure due to misconfiguration.
  metadata:
    verified: true
    max-request: 1
    fofa-query: title="Cube-105 Setup Wizard"
  tags: misconfig,cube,cube105,install,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/wizard/wizard.cs"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - 'Cube-105 Setup Wizard'
          - 'initial setup'
        condition: and

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100f022efe8a74162fd881d3457ef6ebb2637ed114f6003c364bbf92db3a251c2050220653e69be938d3e961f8e8468375f68cd480d0e6a4c998b3c7f4af273020c6bb8:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_cube-105-install-cube-105-exposed-installation.yaml`](../../pocs/2025/2025_cube-105-install-cube-105-exposed-installation.yaml)


## 参考链接

- https://www.scribd.com/document/750003702/nykaa
- https://mygit.osfipin.com/release/128888642
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/cube-105-install.yaml
