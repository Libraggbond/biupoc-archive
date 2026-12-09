---
title: 'proposify-takeover: proposify takeover detection'
cve: ''
severity: 高危
type: ''
vendor: ''
product: proposify-takeover
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/proposify-takeover.yaml
biupoc_url: https://poc.biu.life/ti/WzjikkhZ9NaJGhpsBcm-h4E5ySIAEVkvOSjGAeXdrtQQReiXOusv9FSCf8sIeLHKnz8unvAqVry42RY
references:
- https://beaglesecurity.com/blog/vulnerability/proposify-takeover-detection.html
- https://github.com/ping-0day/templates/blob/main/proposify-takeover.yaml
- https://s4e.io/tools/proposify-takeover-detection-scanner
- https://beaglesecurity.com/blog/author/nash_n_sulthan
- https://github.com/ping-0day/templates
- https://beaglesecurity.com/blog/web-application-vulnerabilities-index.html
- https://github.com/Elsfa7-110/kenzer-templates
- https://www.threatngsecurity.com/subdomain-takeover
- https://github.com/Stratus-Security/Subdominator
---

# proposify-takeover: proposify takeover detection

> 数据来源：[BiuPoC](https://poc.biu.life/ti/WzjikkhZ9NaJGhpsBcm-h4E5ySIAEVkvOSjGAeXdrtQQReiXOusv9FSCf8sIeLHKnz8unvAqVry42RY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：proposify-takeover
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

proposify takeover was detected.

## PoC

```yaml
id: proposify-takeover

info:
  name: proposify takeover detection
  author: pdteam
  severity: high
  description: proposify takeover was detected.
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
          - If you need immediate assistance, please contact <a href="mailto:support@proposify.biz

    extractors:
      - type: dsl
        dsl:
          - cname
# digest: 4a0a0047304502207ddda2f7d286336b630d1639494e6c1e5de262d70a05500d4721a075f58e8717022100b3be7ea82d0e9a99d4a764ea23f5cdccbe911a552117b9c12ea06ac5836f4acc:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_proposify-takeover-proposify-takeover-detection.yaml`](../../pocs/2025/2025_proposify-takeover-proposify-takeover-detection.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/proposify-takeover.yaml
- https://beaglesecurity.com/blog/vulnerability/proposify-takeover-detection.html
- https://github.com/ping-0day/templates/blob/main/proposify-takeover.yaml
- https://s4e.io/tools/proposify-takeover-detection-scanner
- https://beaglesecurity.com/blog/author/nash_n_sulthan
- https://github.com/ping-0day/templates
- https://beaglesecurity.com/blog/web-application-vulnerabilities-index.html
- https://github.com/Elsfa7-110/kenzer-templates
- https://www.threatngsecurity.com/subdomain-takeover
- https://github.com/Stratus-Security/Subdominator
