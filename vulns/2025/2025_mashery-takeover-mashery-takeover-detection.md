---
title: 'mashery-takeover: mashery takeover detection'
cve: ''
severity: 高危
type: ''
vendor: ''
product: mashery
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/mashery-takeover.yaml
biupoc_url: https://poc.biu.life/ti/qTE1Ql2IodHHf-qrGjft4sw1yVnl6eBXio6_aG2-g8WgS5yGtLMTR1AO6u3IZMEc_UbmsDkWhUf0
references:
- https://github.com/ping-0day/templates/blob/main/mashery-takeover.yaml
- https://github.com/EdOverflow/can-i-take-over-xyz/issues/14
- https://hackerone.com/reports/275714
- https://github.com/projectdiscovery/nuclei-templates
- https://github.com/coffinxp/nuclei-templates/blob/main/detect-all-takeovers.yaml
- https://forum.hackthebox.com/t/sub-domain-takeover-tip/1434
- http://x.com/remonsec/status/1521095818681348096
- https://github.com/Elsfa7-110/kenzer-templates
---

# mashery-takeover: mashery takeover detection

> 数据来源：[BiuPoC](https://poc.biu.life/ti/qTE1Ql2IodHHf-qrGjft4sw1yVnl6eBXio6_aG2-g8WgS5yGtLMTR1AO6u3IZMEc_UbmsDkWhUf0) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：mashery
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

mashery takeover was detected.

## PoC

```yaml
id: mashery-takeover

info:
  name: mashery takeover detection
  author: pdteam
  severity: high
  description: mashery takeover was detected.
  reference:
    - https://github.com/EdOverflow/can-i-take-over-xyz/issues/14
  metadata:
    max-request: 1
  tags: takeover,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    matchers-condition: and
    matchers:
      - type: dsl
        dsl:
          - Host != ip

      - type: word
        words:
          - Unrecognized domain <strong>

    extractors:
      - type: dsl
        dsl:
          - cname
# digest: 490a00463044022035328935465ac3d98bd71c8198094de77b850ea4d85294e2c43df9fe73af23c102201ebfdcfabc467d9ab6c48992a21cd414c9062755416b3d2faafe132013a7c252:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_mashery-takeover-mashery-takeover-detection.yaml`](../../pocs/2025/2025_mashery-takeover-mashery-takeover-detection.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/mashery-takeover.yaml
- https://github.com/ping-0day/templates/blob/main/mashery-takeover.yaml
- https://github.com/EdOverflow/can-i-take-over-xyz/issues/14
- https://hackerone.com/reports/275714
- https://github.com/projectdiscovery/nuclei-templates
- https://github.com/coffinxp/nuclei-templates/blob/main/detect-all-takeovers.yaml
- https://forum.hackthebox.com/t/sub-domain-takeover-tip/1434
- http://x.com/remonsec/status/1521095818681348096
- https://github.com/Elsfa7-110/kenzer-templates
