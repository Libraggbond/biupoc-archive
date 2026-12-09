---
title: 'kinsta-takeover: kinsta takeover detection'
cve: ''
severity: 高危
type: ''
vendor: ''
product: kinsta
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/kinsta-takeover.yaml
biupoc_url: https://poc.biu.life/ti/gZfX3oBaZl1Cl5hq-r8H1QiRnfFb--tW_nNQqVFtHQhYhhp4Mm3Gb9t_gq6Yn4-VaY7LNiTlqtE
references:
- https://github.com/ping-0day/templates/blob/main/kinsta-takeover.yaml
- https://s4e.io/tools/kinsta-takeover-detection-scanner
- https://github.com/EdOverflow/can-i-take-over-xyz/issues/48
- https://github.com/InfoSecWarrior/Subdomain-Takeovers
- https://github.com/ping-0day/templates
---

# kinsta-takeover: kinsta takeover detection

> 数据来源：[BiuPoC](https://poc.biu.life/ti/gZfX3oBaZl1Cl5hq-r8H1QiRnfFb--tW_nNQqVFtHQhYhhp4Mm3Gb9t_gq6Yn4-VaY7LNiTlqtE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：kinsta
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

kinsta takeover was detected.

## PoC

```yaml
id: kinsta-takeover

info:
  name: kinsta takeover detection
  author: pdteam
  severity: high
  description: kinsta takeover was detected.
  reference:
    - https://github.com/EdOverflow/can-i-take-over-xyz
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
          - No Site For Domain

    extractors:
      - type: dsl
        dsl:
          - cname
# digest: 490a0046304402200e2ae3e32087d0e77c545ba74a8768748bf989f7df17264b6e5c0941c1d45e00022063b62da8b426f39c8b8bc0464066aecf4dbf3b9fda7d9551a821ae0024efd61c:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_kinsta-takeover-kinsta-takeover-detection.yaml`](../../pocs/2025/2025_kinsta-takeover-kinsta-takeover-detection.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/kinsta-takeover.yaml
- https://github.com/ping-0day/templates/blob/main/kinsta-takeover.yaml
- https://s4e.io/tools/kinsta-takeover-detection-scanner
- https://github.com/EdOverflow/can-i-take-over-xyz/issues/48
- https://github.com/InfoSecWarrior/Subdomain-Takeovers
- https://github.com/ping-0day/templates
