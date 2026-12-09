---
title: 'collibra-properties: Collibra Properties Exposure'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Collibra Properties
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/collibra-properties.yaml
biupoc_url: https://poc.biu.life/ti/8q23opn8IveZRuNR455jYQWcyi6U5pjUv26xzDXyXewnL57rFapzX0NevTzomAtdCZOY6-RpFkC-CrPH
references:
- https://s4e.io/tools/collibra-config-exposure-scanner
- https://nuclei-templates.com/vulnerability/dast/
- https://www.scribd.com/document/750003702/nykaa
---

# collibra-properties: Collibra Properties Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/8q23opn8IveZRuNR455jYQWcyi6U5pjUv26xzDXyXewnL57rFapzX0NevTzomAtdCZOY6-RpFkC-CrPH) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Collibra Properties
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Detected exposed Collibra Properties.

## PoC

```yaml
id: collibra-properties

info:
  name: Collibra Properties Exposure
  author: 0xPugal
  severity: high
  description: Detected exposed Collibra Properties.
  reference:
    - https://twitter.com/shaybt12/status/1662431219223605254
  metadata:
    verified: true
    max-request: 3
  tags: exposure,config,collibra-properties,collibra,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/collibra.properties"
      - "{{BaseURL}}/app/collibra.properties"
      - "{{BaseURL}}/src/collibra.properties"

    stop-at-first-match: true

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - 'collibra.url'
          - 'collibra.port'
          - 'collibra.user'
          - 'collibra.password'
        condition: or

      - type: word
        part: header
        words:
          - "text/plain"
          - "bytes"
        condition: or

      - type: word
        part: header
        words:
          - "text/html"
        negative: true

      - type: status
        status:
          - 200
# digest: 4a0a0047304502207116a2503186a358e31a956a4878c11ed6915eb94ba79375268ad504dcea691b0221009414fd767ff58a307a8874922887685e030534394565f19d9c0b551570aa93c6:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_collibra-properties-collibra-properties-exposure.yaml`](../../pocs/2025/2025_collibra-properties-collibra-properties-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/collibra-properties.yaml
- https://s4e.io/tools/collibra-config-exposure-scanner
- https://nuclei-templates.com/vulnerability/dast/
- https://www.scribd.com/document/750003702/nykaa
