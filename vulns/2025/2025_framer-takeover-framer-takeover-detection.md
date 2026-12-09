---
title: 'framer-takeover: Framer Takeover Detection'
cve: ''
severity: 高危
type: ''
vendor: ''
product: framer takeover
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/framer-takeover.yaml
biupoc_url: https://poc.biu.life/ti/dLKq4y02x8mayDSjm8fEUg2IWWgKd1DgSxI1mE47ia-qGx-bt2Mf-T6IKHdi2z3vXJ8Kp9L1RTdr
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/framer-takeover.yaml
- https://s4e.io/tools/framer-takeover-detection-scanner
- https://www.linkedin.com/posts/amjadali110_cybersecurity-bugbounty-nuclei-activity-7371591004786929664-T1LT
- https://github.com/EdOverflow/can-i-take-over-xyz/issues/439
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.9
---

# framer-takeover: Framer Takeover Detection

> 数据来源：[BiuPoC](https://poc.biu.life/ti/dLKq4y02x8mayDSjm8fEUg2IWWgKd1DgSxI1mE47ia-qGx-bt2Mf-T6IKHdi2z3vXJ8Kp9L1RTdr) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：framer takeover
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Framer takeover was detected.

## PoC

```yaml
id: framer-takeover

info:
  name: Framer Takeover Detection
  author: Amjad Ali
  severity: high
  description: |
    Framer takeover was detected.
  reference:
    - https://www.framer.com/developers/
  metadata:
    max-request: 1
    shodan-query: html:"Site Not Found | Framer"
    fofa-query: body="Site Not Found | Framer"
  tags: takeover,framer,vuln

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
        part: body
        words:
          - "Site Not Found | Framer"

      - type: word
        part: content_type
        words:
          - "text/html"

    extractors:
      - type: dsl
        dsl:
          - cname
# digest: 4b0a00483046022100a9416e15a0dbb2fcd50b810477671ff788c91c9e28c5a9e0ebe81e6f8992113402210097fbd8f191c485ab848ecb2dc0b19a3cd1f32f03cd92af640bc2339e452d30a2:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_framer-takeover-framer-takeover-detection.yaml`](../../pocs/2025/2025_framer-takeover-framer-takeover-detection.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/framer-takeover.yaml
- https://s4e.io/tools/framer-takeover-detection-scanner
- https://www.linkedin.com/posts/amjadali110_cybersecurity-bugbounty-nuclei-activity-7371591004786929664-T1LT
- https://github.com/EdOverflow/can-i-take-over-xyz/issues/439
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.9
