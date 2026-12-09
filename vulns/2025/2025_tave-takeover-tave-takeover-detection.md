---
title: 'tave-takeover: tave takeover detection'
cve: ''
severity: 高危
type: ''
vendor: ''
product: tave takeover
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/tave-takeover.yaml
biupoc_url: https://poc.biu.life/ti/6KjinYm7lQMcXtRZY1wtJ6pGdIObbTVFnnxfMVsZDP9wrvxr7gBAu-ugafdOgZGah7WrCIer
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/tave-takeover.yaml
- https://github.com/ping-0day/templates/blob/main/tave-takeover.yaml
- https://s4e.io/tools/tave-takeover-detection-scanner
- https://github.com/EdOverflow/can-i-take-over-xyz/issues/323
- https://www.hackerone.com/blog/guide-subdomain-takeovers-20
---

# tave-takeover: tave takeover detection

> 数据来源：[BiuPoC](https://poc.biu.life/ti/6KjinYm7lQMcXtRZY1wtJ6pGdIObbTVFnnxfMVsZDP9wrvxr7gBAu-ugafdOgZGah7WrCIer) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：tave takeover
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

tave takeover was detected.

## PoC

```yaml
id: tave-takeover

info:
  name: tave takeover detection
  author: pdteam
  severity: high
  description: tave takeover was detected.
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
          - "<h1>Error 404: Page Not Found</h1>"

    extractors:
      - type: dsl
        dsl:
          - cname
# digest: 490a0046304402200676bd12a2c407c6ad190de0d65837d10d32d071798db2b7f6d01bfa3aa89ad402201100b01179388b13bc2afc30d6df9b1c3fd5cfe5047ad1262b3a3dac5ff567b8:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_tave-takeover-tave-takeover-detection.yaml`](../../pocs/2025/2025_tave-takeover-tave-takeover-detection.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/tave-takeover.yaml
- https://github.com/ping-0day/templates/blob/main/tave-takeover.yaml
- https://s4e.io/tools/tave-takeover-detection-scanner
- https://github.com/EdOverflow/can-i-take-over-xyz/issues/323
- https://www.hackerone.com/blog/guide-subdomain-takeovers-20
