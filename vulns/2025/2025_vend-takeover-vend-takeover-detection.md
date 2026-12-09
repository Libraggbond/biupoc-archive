---
title: 'vend-takeover: vend takeover detection'
cve: ''
severity: 高危
type: ''
vendor: ''
product: vend-takeover
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/vend-takeover.yaml
biupoc_url: https://poc.biu.life/ti/mXOVtybyXw5B4uvq3PZiQVcOyrOwvwU19Ti1mU1tR6fnBuRYmJn-ET74gc10C_Par3JJAJkv
references:
- https://github.com/ping-0day/templates/blob/main/vend-takeover.yaml
- https://github.com/EdOverflow/can-i-take-over-xyz
- https://projectdiscovery.io/blog/guide-to-dns-takeovers
- https://github.com/Elsfa7-110/kenzer-templates
- https://www.hackerone.com/blog/guide-subdomain-takeovers-20
- https://developer.mozilla.org/en-US/docs/Web/Security/Attacks/Subdomain_takeover
---

# vend-takeover: vend takeover detection

> 数据来源：[BiuPoC](https://poc.biu.life/ti/mXOVtybyXw5B4uvq3PZiQVcOyrOwvwU19Ti1mU1tR6fnBuRYmJn-ET74gc10C_Par3JJAJkv) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：vend-takeover
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

vend takeover was detected.

## PoC

```yaml
id: vend-takeover

info:
  name: vend takeover detection
  author: pdteam
  severity: high
  description: vend takeover was detected.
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
          - Looks like you've traveled too far into cyberspace.

    extractors:
      - type: dsl
        dsl:
          - cname
# digest: 4a0a00473045022100b474d4c1a807cb8469510d1396dac8f15f55118ec4cef46de2d71c384c4a346d02206f1de630204469ef72aa37275756ad7b53c19b96cb2e830f3dca2e7c0517fc4f:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_vend-takeover-vend-takeover-detection.yaml`](../../pocs/2025/2025_vend-takeover-vend-takeover-detection.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/vend-takeover.yaml
- https://github.com/ping-0day/templates/blob/main/vend-takeover.yaml
- https://github.com/EdOverflow/can-i-take-over-xyz
- https://projectdiscovery.io/blog/guide-to-dns-takeovers
- https://github.com/Elsfa7-110/kenzer-templates
- https://www.hackerone.com/blog/guide-subdomain-takeovers-20
- https://developer.mozilla.org/en-US/docs/Web/Security/Attacks/Subdomain_takeover
