---
title: 'wix-takeover: Wix Takeover Detection'
cve: ''
severity: 高危
type: ''
vendor: ''
product: wix takeover
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/wix-takeover.yaml
biupoc_url: https://poc.biu.life/ti/qbqSPXniB51NkLSYz09XGHgv7T8GtaABVChY9Sha7Pd-hEsciQhxkzSBh5CylqWF2n_7hYYp
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/wix-takeover.yaml
- https://github.com/EdOverflow/can-i-take-over-xyz/issues/231
- https://s4e.io/tools/wix-takeover-detection-scanner
- https://www.sprocketsecurity.com/blog/subdomain-takeovers-its-always-dns
- https://blog.darklab.hk/tag/wix-takeover/
- https://medium.com/@Xt3sY/subdomain-takeover-d734da4d2d41
- https://github.com/EdOverflow/can-i-take-over-xyz
- https://hackerone.com/reports/1256389
- https://www.hackerone.com/blog/guide-subdomain-takeovers-20
- https://github.com/projectdiscovery/nuclei-templates/pull/13477
---

# wix-takeover: Wix Takeover Detection

> 数据来源：[BiuPoC](https://poc.biu.life/ti/qbqSPXniB51NkLSYz09XGHgv7T8GtaABVChY9Sha7Pd-hEsciQhxkzSBh5CylqWF2n_7hYYp) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：wix takeover
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

This subdomain take over would only work on an edge case when the account was deleted. You will need a premium account (~ US$7) to test the take over.

## PoC

```yaml
id: wix-takeover

info:
  name: Wix Takeover Detection
  author: harshinsecurity,philippedelteil,zy9ard3
  severity: high
  description: This subdomain take over would only work on an edge case when the account was deleted. You will need a premium account (~ US$7) to test the take over.
  reference:
    - https://github.com/EdOverflow/can-i-take-over-xyz/issues/231
  metadata:
    max-request: 1
  tags: takeover,wix,vuln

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
          - 'ConnectYourDomain Error | Wix.com'

      - type: status
        status:
          - 404

      - type: dsl
        dsl:
          - '!contains(host,".wix.com")'
          - '!contains(host,".wixdns.net")'
        condition: or

    extractors:
      - type: dsl
        dsl:
          - cname
# digest: 4a0a00473045022100866312995e9566ab0eda84936f40d3f693beeca2d21d612bfb41dd8a459b7c5b02206fc03e87c818e7bba6f1b994435d3efcb400c898da136468b63dfb81bc9f2d07:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_wix-takeover-wix-takeover-detection.yaml`](../../pocs/2025/2025_wix-takeover-wix-takeover-detection.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/wix-takeover.yaml
- https://github.com/EdOverflow/can-i-take-over-xyz/issues/231
- https://s4e.io/tools/wix-takeover-detection-scanner
- https://www.sprocketsecurity.com/blog/subdomain-takeovers-its-always-dns
- https://blog.darklab.hk/tag/wix-takeover/
- https://medium.com/@Xt3sY/subdomain-takeover-d734da4d2d41
- https://github.com/EdOverflow/can-i-take-over-xyz
- https://hackerone.com/reports/1256389
- https://www.hackerone.com/blog/guide-subdomain-takeovers-20
- https://github.com/projectdiscovery/nuclei-templates/pull/13477
