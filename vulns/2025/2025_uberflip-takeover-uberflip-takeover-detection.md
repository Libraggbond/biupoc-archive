---
title: 'uberflip-takeover: Uberflip Takeover Detection'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Uberflip
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/uberflip-takeover.yaml
biupoc_url: https://poc.biu.life/ti/Tg_AQW7_DbSKGjgzkKnB1yF4YgL4TQ_niIH8xuobR5rcWBjT_nUkjfdU_7UAVMbSDjGImMbm-lG_9TE
references:
- https://github.com/ping-0day/templates/blob/main/uberflip-takeover.yaml
- https://s4e.io/tools/uberflip-takeover-detection-scanner
- https://github.com/EdOverflow/can-i-take-over-xyz/issues/150
- https://github.com/projectdiscovery/nuclei-templates
- https://github.com/EdOverflow/can-i-take-over-xyz
- https://github.com/coffinxp/nuclei-templates/blob/main/detect-all-takeovers.yaml
- https://hackerone.com/reports/863551
- https://github.com/ping-0day/templates
- https://github.com/InfoSecWarrior/Subdomain-Takeovers
- https://github.com/edoardottt/takeover
---

# uberflip-takeover: Uberflip Takeover Detection

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Tg_AQW7_DbSKGjgzkKnB1yF4YgL4TQ_niIH8xuobR5rcWBjT_nUkjfdU_7UAVMbSDjGImMbm-lG_9TE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Uberflip
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Uberflip takeover was detected.

## PoC

```yaml
id: uberflip-takeover

info:
  name: Uberflip Takeover Detection
  author: pdteam
  severity: high
  description: Uberflip takeover was detected.
  reference:
    - https://github.com/EdOverflow/can-i-take-over-xyz/issues/150
    - https://hackerone.com/reports/863551
  metadata:
    max-request: 1
  tags: takeover,uberflip,hackerone,vuln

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
          - "Non-hub domain, The URL you've accessed does not provide a hub."

    extractors:
      - type: dsl
        dsl:
          - cname
# digest: 4a0a00473045022100f82445e425315f5d432aba4a5720b732d5aedc602408f41e86478e728baf03f7022078c33ff4a4a92c685951f614100779c8287d813eb5feddd561ba654784de27d4:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_uberflip-takeover-uberflip-takeover-detection.yaml`](../../pocs/2025/2025_uberflip-takeover-uberflip-takeover-detection.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/uberflip-takeover.yaml
- https://github.com/ping-0day/templates/blob/main/uberflip-takeover.yaml
- https://s4e.io/tools/uberflip-takeover-detection-scanner
- https://github.com/EdOverflow/can-i-take-over-xyz/issues/150
- https://github.com/projectdiscovery/nuclei-templates
- https://github.com/EdOverflow/can-i-take-over-xyz
- https://github.com/coffinxp/nuclei-templates/blob/main/detect-all-takeovers.yaml
- https://hackerone.com/reports/863551
- https://github.com/ping-0day/templates
- https://github.com/InfoSecWarrior/Subdomain-Takeovers
- https://github.com/edoardottt/takeover
