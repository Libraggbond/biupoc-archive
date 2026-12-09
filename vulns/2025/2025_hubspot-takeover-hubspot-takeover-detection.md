---
title: 'hubspot-takeover: hubspot takeover detection'
cve: ''
severity: 高危
type: ''
vendor: ''
product: hubspot
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/hubspot-takeover.yaml
biupoc_url: https://poc.biu.life/ti/pqAHlCcBG5ZRA7Lxp_naFVKQFDeK9QtpF2coZjnYbxMzQR65qbmmvfaRD4iM_9YSryc3B88zdGXS
references:
- https://infosecwriteups.com/hubspot-full-account-takeover-in-bug-bounty-4e2047914ab5
- https://github.com/EdOverflow/can-i-take-over-xyz/issues/59
- https://hackerone.com/hubspot/policy_scopes
- https://www.halosecurity.com/prevent-subdomain-takeovers
- https://hackerone.com/reports/38007
- https://omar0x01.medium.com/
- https://www.scribd.com/document/750003702/nykaa
- https://hackerone.com/hubspot
- https://infosecwriteups.com/company-building-takeover-10a422385390
---

# hubspot-takeover: hubspot takeover detection

> 数据来源：[BiuPoC](https://poc.biu.life/ti/pqAHlCcBG5ZRA7Lxp_naFVKQFDeK9QtpF2coZjnYbxMzQR65qbmmvfaRD4iM_9YSryc3B88zdGXS) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：hubspot
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

hubspot takeover was detected.

## PoC

```yaml
id: hubspot-takeover

info:
  name: hubspot takeover detection
  author: pdteam
  severity: high
  description: hubspot takeover was detected.
  reference:
    - https://github.com/EdOverflow/can-i-take-over-xyz/issues/59
    - https://hackerone.com/reports/335330
  metadata:
    max-request: 1
  tags: takeover,hubspot,hackerone,vuln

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
          - "Domain not found"
          - "does not exist in our system"
        condition: and

    extractors:
      - type: dsl
        dsl:
          - cname

  - method: GET
    path:
      - "{{BaseURL}}"

    host-redirects: true
    max-redirects: 3

    matchers-condition: and
    matchers:
      - type: dsl
        dsl:
          - 'status_code == 404'
          - 'contains(to_lower(header), "x-hubspot-notfound")'
          - 'contains_all(to_lower(header), "x-hs-cfworker-meta", "{\"resolver\":\"notfoundresolver\"}")'
        condition: and

    extractors:
      - type: kval
        name: hubspot-reason
        kval:
          - x_hs_reason
# digest: 490a004630440220685ba227b214a729fd8d465f39a23f66c7e5aff8645e83a9fcbb3d603557de4802201fc19295566da28de4f537d394962ed4a4a1fc4762632e8ff7df7f7e878aa48c:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_hubspot-takeover-hubspot-takeover-detection.yaml`](../../pocs/2025/2025_hubspot-takeover-hubspot-takeover-detection.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/hubspot-takeover.yaml
- https://infosecwriteups.com/hubspot-full-account-takeover-in-bug-bounty-4e2047914ab5
- https://github.com/EdOverflow/can-i-take-over-xyz/issues/59
- https://hackerone.com/hubspot/policy_scopes
- https://www.halosecurity.com/prevent-subdomain-takeovers
- https://hackerone.com/reports/38007
- https://omar0x01.medium.com/
- https://www.scribd.com/document/750003702/nykaa
- https://hackerone.com/hubspot
- https://infosecwriteups.com/company-building-takeover-10a422385390
