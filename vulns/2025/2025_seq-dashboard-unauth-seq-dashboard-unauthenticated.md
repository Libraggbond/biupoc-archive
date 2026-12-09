---
title: 'seq-dashboard-unauth: Seq Dashboard - Unauthenticated'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Seq Dashboard
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/seq-dashboard-unath.yaml
biupoc_url: https://poc.biu.life/ti/uTOuECmGBP-B-43rJP8Gz1geH8vpIBuUU9jYgRPnKGRGklGHnAK1OFRp7Ih1MCidlN1MJPeQJq5AOyRzn4I8bYdlRQ
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/generic/seq-dashboard-unauth.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.9.1
- https://s4e.io/tools/seq-dashboard-unauthenticated-access-scanner
- https://github.com/projectdiscovery/nuclei-templates
- https://datalust.co/
---

# seq-dashboard-unauth: Seq Dashboard - Unauthenticated

> 数据来源：[BiuPoC](https://poc.biu.life/ti/uTOuECmGBP-B-43rJP8Gz1geH8vpIBuUU9jYgRPnKGRGklGHnAK1OFRp7Ih1MCidlN1MJPeQJq5AOyRzn4I8bYdlRQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Seq Dashboard
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Seq is exposed without authentication

## PoC

```yaml
id: seq-dashboard-unauth

info:
  name: Seq Dashboard - Unauthenticated
  author: DhiyaneshDK
  severity: high
  description: |
    Seq is exposed without authentication
  metadata:
    verified: true
    max-request: 1
    shodan-query: title:"Seq"
  tags: misconfig,exposure,seq,dashboard,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/#/dashboards"

    host-redirects: true
    max-redirects: 2

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - 'Log out'
          - 'dashboards</a>'
        condition: and

      - type: status
        status:
          - 200
# digest: 4a0a0047304502207148431860fda9d79cbe913ca55a39a2ecc8ebfcc3c289703f5daf634ca4af9a022100e028e24e1b1053761718eb03420329bfa6152d8e61aa46eda19a7c32aa035722:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_seq-dashboard-unauth-seq-dashboard-unauthenticated.yaml`](../../pocs/2025/2025_seq-dashboard-unauth-seq-dashboard-unauthenticated.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/seq-dashboard-unath.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/generic/seq-dashboard-unauth.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.9.1
- https://s4e.io/tools/seq-dashboard-unauthenticated-access-scanner
- https://github.com/projectdiscovery/nuclei-templates
- https://datalust.co/
