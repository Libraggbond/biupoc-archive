---
title: 'hatenablog-takeover: Hatenablog Takeover Detection'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Hatenablog
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/hatenablog-takeover.yaml
biupoc_url: https://poc.biu.life/ti/OWoQyw0KUXuoPVgp4VrEV2rKDGJlMoznzm0LQE_DdHzqf5ivMNS0PJcAzsY5JkG5ZqGmpbS2DB_s8zaiMg
references:
- https://beaglesecurity.com/blog/vulnerability/hatenablog-takeover-detection.html
- https://dharada1.medium.com/subdomain-takeover-on-hatenablog-com-%E3%81%AF%E3%81%A6%E3%81%AA%E3%83%96%E3%83%AD%E3%82%B0-2cb3576bf881
- https://s4e.io/tools/hatenablog-takeover-detection-scanner
- https://github.com/ping-0day/templates/blob/main/hatenablog-takeover.yaml
- https://beaglesecurity.com/blog/web-application-vulnerabilities-index.html
---

# hatenablog-takeover: Hatenablog Takeover Detection

> 数据来源：[BiuPoC](https://poc.biu.life/ti/OWoQyw0KUXuoPVgp4VrEV2rKDGJlMoznzm0LQE_DdHzqf5ivMNS0PJcAzsY5JkG5ZqGmpbS2DB_s8zaiMg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Hatenablog
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Hatenablog takeover was detected.

## PoC

```yaml
id: hatenablog-takeover

info:
  name: Hatenablog Takeover Detection
  author: pdteam
  severity: high
  description: Hatenablog takeover was detected.
  reference:
    - https://beaglesecurity.com/blog/vulnerability/hatenablog-takeover-detection.html
    - https://github.com/EdOverflow/can-i-take-over-xyz
  metadata:
    max-request: 1
  tags: takeover,hatenablog,vuln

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
          - "404 Blog is not found"

    extractors:
      - type: dsl
        dsl:
          - cname
# digest: 4a0a00473045022100eae099d542ac2a467850d1a59029ffaf171ef76920b113cf848bbc211192fec002203f9582840d040639971cbd97681bca8f51674d79c9a14bd940a9274dda1de894:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_hatenablog-takeover-hatenablog-takeover-detection.yaml`](../../pocs/2025/2025_hatenablog-takeover-hatenablog-takeover-detection.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/hatenablog-takeover.yaml
- https://beaglesecurity.com/blog/vulnerability/hatenablog-takeover-detection.html
- https://dharada1.medium.com/subdomain-takeover-on-hatenablog-com-%E3%81%AF%E3%81%A6%E3%81%AA%E3%83%96%E3%83%AD%E3%82%B0-2cb3576bf881
- https://s4e.io/tools/hatenablog-takeover-detection-scanner
- https://github.com/ping-0day/templates/blob/main/hatenablog-takeover.yaml
- https://beaglesecurity.com/blog/web-application-vulnerabilities-index.html
