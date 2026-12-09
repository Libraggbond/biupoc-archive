---
title: 'short-io-takeover: Short.io takeover detection'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Short.io
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/short-io.yaml
biupoc_url: https://poc.biu.life/ti/Ft6SC6wBMiYeEiImUwILt-FO-Oj8cwTj_xcBVV-B-DlYkof-1mP7UkijQoR2AWggUgnfLsD6NTRqWLcgRA
references:
- https://github.com/EdOverflow/can-i-take-over-xyz/issues/260
- https://s4e.io/tools/short-io-takeover-detection-scanner
- https://github.com/ping-0day/templates/blob/main/short-io.yaml
- https://github.com/InfoSecWarrior/Subdomain-Takeovers/blob/main/README.md
- https://github.com/EdOverflow/can-i-take-over-xyz
- https://docs.short.io/articles/domain-setup-guides/subdomain-setup-guides/general-instructions-how-to-setup-your-own-subdomain
- https://www.upguard.com/security-report/short-io
---

# short-io-takeover: Short.io takeover detection

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Ft6SC6wBMiYeEiImUwILt-FO-Oj8cwTj_xcBVV-B-DlYkof-1mP7UkijQoR2AWggUgnfLsD6NTRqWLcgRA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Short.io
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Short.io takeover was detected.

## PoC

```yaml
id: short-io-takeover

info:
  name: Short.io takeover detection
  author: philippedelteil
  severity: high
  description: Short.io takeover was detected.
  reference:
    - https://github.com/EdOverflow/can-i-take-over-xyz/issues/260
  metadata:
    max-request: 1
  tags: takeover,short.io,vuln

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
          - "Link does not exist"
          - "This domain is not configured on Short.io"
        condition: and

    extractors:
      - type: dsl
        dsl:
          - cname
# digest: 4b0a00483046022100a3c056cc48f6e08590c7669f8afbbd247fb819d707bb6289284853a09841ebd0022100d36befde1c081157bc01a059e0195f6b2f6db4ca7154a552c8032b1e153f2cfa:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_short-io-takeover-short-io-takeover-detection.yaml`](../../pocs/2025/2025_short-io-takeover-short-io-takeover-detection.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/short-io.yaml
- https://github.com/EdOverflow/can-i-take-over-xyz/issues/260
- https://s4e.io/tools/short-io-takeover-detection-scanner
- https://github.com/ping-0day/templates/blob/main/short-io.yaml
- https://github.com/InfoSecWarrior/Subdomain-Takeovers/blob/main/README.md
- https://github.com/EdOverflow/can-i-take-over-xyz
- https://docs.short.io/articles/domain-setup-guides/subdomain-setup-guides/general-instructions-how-to-setup-your-own-subdomain
- https://www.upguard.com/security-report/short-io
