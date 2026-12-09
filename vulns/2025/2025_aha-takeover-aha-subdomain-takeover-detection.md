---
title: 'aha-takeover: Aha - Subdomain Takeover Detection'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Aha
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/aha-takeover.yaml
biupoc_url: https://poc.biu.life/ti/nLae0b_GyCPnzoXwS5yisaxjD1p9YAt1zsNkbPy8lMGVZu5xBrazDeSJWDUvzBRFDCEhsaltZ9A7CReMFMd2DsFc4w
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/aha-takeover.yaml
- https://www.hackerone.com/blog/guide-subdomain-takeovers-20
- https://github.com/ping-0day/templates/blob/main/aha-takeover.yaml
- https://github.com/EdOverflow/can-i-take-over-xyz
- https://s4e.io/tools/aha-takeover-detection-scanner
- https://github.com/0xmaximus/final_freaking_nuclei_templates/blob/main/aha-takeover.yaml
---

# aha-takeover: Aha - Subdomain Takeover Detection

> 数据来源：[BiuPoC](https://poc.biu.life/ti/nLae0b_GyCPnzoXwS5yisaxjD1p9YAt1zsNkbPy8lMGVZu5xBrazDeSJWDUvzBRFDCEhsaltZ9A7CReMFMd2DsFc4w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Aha
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

An Aha subdomain takeover was detected.

## PoC

```yaml
id: aha-takeover

info:
  name: Aha - Subdomain Takeover Detection
  author: pdteam
  severity: high
  description: An Aha subdomain takeover was detected.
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
          - There is no portal here ... sending you back to Aha!

    extractors:
      - type: dsl
        dsl:
          - cname
# digest: 4b0a004830460221008398fae2cd19c783d4f0b694d567fa1c3ac7060bba258c9c8827cf2295763f650221008474ad5cd56c2e01a4a6554495f97d88a1f36f7777968ddcac8fc7baa8ea606b:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_aha-takeover-aha-subdomain-takeover-detection.yaml`](../../pocs/2025/2025_aha-takeover-aha-subdomain-takeover-detection.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/aha-takeover.yaml
- https://www.hackerone.com/blog/guide-subdomain-takeovers-20
- https://github.com/ping-0day/templates/blob/main/aha-takeover.yaml
- https://github.com/EdOverflow/can-i-take-over-xyz
- https://s4e.io/tools/aha-takeover-detection-scanner
- https://github.com/0xmaximus/final_freaking_nuclei_templates/blob/main/aha-takeover.yaml
