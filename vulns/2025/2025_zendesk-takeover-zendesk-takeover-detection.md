---
title: 'zendesk-takeover: Zendesk Takeover Detection'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Zendesk
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/zendesk-takeover.yaml
biupoc_url: https://poc.biu.life/ti/UL008RwBTXU3YodBDMe7C2O5sFGs-aBduS_wg4GMxyCV7nyaE1loahTVQalnGu6S5lZOoEba2dJ3iQ
references:
- https://s4e.io/tools/zendesk-takeover-detection-scanner
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/zendesk-takeover.yaml
- https://subdomainchecker.com/subdomain-takeover/zendesk
- https://github.com/ping-0day/templates/blob/main/zendesk-takeover.yaml
- https://infosecwriteups.com/the-unexpected-bounty-a-story-of-zendesk-takeover-on-redacted-com-f2aa96ce2026
- https://github.com/EdOverflow/can-i-take-over-xyz/issues/23
- https://hackerone.com/reports/869605
- https://medium.com/@hacker00x1/chapter-14-subdomain-takeover-5256ee9f54c5
---

# zendesk-takeover: Zendesk Takeover Detection

> 数据来源：[BiuPoC](https://poc.biu.life/ti/UL008RwBTXU3YodBDMe7C2O5sFGs-aBduS_wg4GMxyCV7nyaE1loahTVQalnGu6S5lZOoEba2dJ3iQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Zendesk
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Zendesk takeover was detected.

## PoC

```yaml
id: zendesk-takeover

info:
  name: Zendesk Takeover Detection
  author: pdteam
  severity: high
  description: Zendesk takeover was detected.
  reference:
    - https://github.com/EdOverflow/can-i-take-over-xyz/issues/23
    - https://hackerone.com/reports/869605
    - https://hackerone.com/reports/759454
  metadata:
    max-request: 1
  tags: takeover,zendesk,hackerone,vuln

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
          - "this help centre no longer exists"
          - "Help Centre Closed"
        case-insensitive: true
        condition: or

    extractors:
      - type: dsl
        dsl:
          - cname
# digest: 4a0a00473045022100b0abf024d887fcf45f6260b6b61e362d757306d90acebf1e9e8e347bdb45f8990220265b82d8c7757ee930ced3f2259d17d017245f9617a3eefbcaea622ba69117f1:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_zendesk-takeover-zendesk-takeover-detection.yaml`](../../pocs/2025/2025_zendesk-takeover-zendesk-takeover-detection.yaml)


## 参考链接

- https://s4e.io/tools/zendesk-takeover-detection-scanner
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/zendesk-takeover.yaml
- https://subdomainchecker.com/subdomain-takeover/zendesk
- https://github.com/ping-0day/templates/blob/main/zendesk-takeover.yaml
- https://infosecwriteups.com/the-unexpected-bounty-a-story-of-zendesk-takeover-on-redacted-com-f2aa96ce2026
- https://github.com/EdOverflow/can-i-take-over-xyz/issues/23
- https://hackerone.com/reports/869605
- https://medium.com/@hacker00x1/chapter-14-subdomain-takeover-5256ee9f54c5
