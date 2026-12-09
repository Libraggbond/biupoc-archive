---
title: 'wufoo-takeover: wufoo takeover detection'
cve: ''
severity: 高危
type: ''
vendor: ''
product: wufoo
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/wufoo-takeover.yaml
biupoc_url: https://poc.biu.life/ti/hnqXpurrnf_5KU0z_N350WNKHrN0Wp6bOe34vxOh5Tb5fo_HkVFfwzLNg7K2jBHTzJOPPSBjQw
references:
- https://s4e.io/tools/wufoo-takeover-detection-scanner
- https://github.com/ping-0day/templates/blob/main/wufoo-takeover.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/wufoo-takeover.yaml
- https://github.com/EdOverflow/can-i-take-over-xyz
---

# wufoo-takeover: wufoo takeover detection

> 数据来源：[BiuPoC](https://poc.biu.life/ti/hnqXpurrnf_5KU0z_N350WNKHrN0Wp6bOe34vxOh5Tb5fo_HkVFfwzLNg7K2jBHTzJOPPSBjQw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：wufoo
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

wufoo takeover was detected.

## PoC

```yaml
id: wufoo-takeover

info:
  name: wufoo takeover detection
  author: pdteam
  severity: high
  description: wufoo takeover was detected.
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
          - Profile not found
          - Hmmm....something is not right.
        condition: and

    extractors:
      - type: dsl
        dsl:
          - cname
# digest: 4b0a00483046022100ae4326442929b8b6dd38be67d92c97d17f16a1888f157e8a60c6c6232aa210cc022100a78fcc21b495caa843feaaac3e0d7c0a459f09ad4cf5ec0aa65d648893b4ac17:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_wufoo-takeover-wufoo-takeover-detection.yaml`](../../pocs/2025/2025_wufoo-takeover-wufoo-takeover-detection.yaml)


## 参考链接

- https://s4e.io/tools/wufoo-takeover-detection-scanner
- https://github.com/ping-0day/templates/blob/main/wufoo-takeover.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/wufoo-takeover.yaml
- https://github.com/EdOverflow/can-i-take-over-xyz
