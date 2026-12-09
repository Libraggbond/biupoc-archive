---
title: 'tilda-takeover: tilda takeover detection'
cve: ''
severity: 高危
type: ''
vendor: ''
product: tilda-takeover
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/tilda-takeover.yaml
biupoc_url: https://poc.biu.life/ti/Sv3MRth91dZH1JaiZGtOU09MBfiVlFBpxSaC3lSnMV101w0kfKcvT1ShhlZMMBLPACF6EbB_ZA
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/tilda-takeover.yaml
- https://github.com/EdOverflow/can-i-take-over-xyz/issues/155
- https://s4e.io/tools/tilda-takeover-detection-scanner
- https://www.hackerone.com/blog/guide-subdomain-takeovers-20
- https://github.com/EdOverflow/can-i-take-over-xyz
- https://www.exploit-db.com/docs/english/46415-the-ultimate-guide-for-subdomain-takeover-with-practical.pdf
- https://github.com/edoardottt/takeover
---

# tilda-takeover: tilda takeover detection

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Sv3MRth91dZH1JaiZGtOU09MBfiVlFBpxSaC3lSnMV101w0kfKcvT1ShhlZMMBLPACF6EbB_ZA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：tilda-takeover
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Tilda takeover was detected.

## PoC

```yaml
id: tilda-takeover

info:
  name: tilda takeover detection
  author: pdteam
  severity: high
  description: Tilda takeover was detected.
  reference:
    - https://github.com/EdOverflow/can-i-take-over-xyz/issues/155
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
          - Please go to the site settings and put the domain name in the Domain tab.

      - type: word
        words:
          - "<title>Please renew your subscription</title>"
        negative: true

    extractors:
      - type: dsl
        dsl:
          - cname
# digest: 490a00463044022065f1869833cb0d262f78d3f31ea77f2be0cdb2cf8c659110675c23dcffc45eb1022023a70ae55062441511876c626f7c525e235c730766efddd15d1be0ecbdd77d1d:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_tilda-takeover-tilda-takeover-detection.yaml`](../../pocs/2025/2025_tilda-takeover-tilda-takeover-detection.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/tilda-takeover.yaml
- https://github.com/EdOverflow/can-i-take-over-xyz/issues/155
- https://s4e.io/tools/tilda-takeover-detection-scanner
- https://www.hackerone.com/blog/guide-subdomain-takeovers-20
- https://github.com/EdOverflow/can-i-take-over-xyz
- https://www.exploit-db.com/docs/english/46415-the-ultimate-guide-for-subdomain-takeover-with-practical.pdf
- https://github.com/edoardottt/takeover
