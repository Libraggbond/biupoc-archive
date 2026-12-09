---
title: 'netlify-takeover: netlify takeover detection'
cve: ''
severity: 高危
type: ''
vendor: ''
product: netlify
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/netlify-takeover.yaml
biupoc_url: https://poc.biu.life/ti/ImxTiatGoVfKBcTsYGWI4te9d7vFVTXvLnlnSKHgyw98z_ZMHwRB5Y49T02PojmvhaWW5wSmJeq4
references:
- https://github.com/ping-0day/templates/blob/main/netlify-takeover.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/netlify-takeover.yaml
- https://github.com/EdOverflow/can-i-take-over-xyz/issues/40
- https://subdomainchecker.com/subdomain-takeover/netlify-app
- https://domainpreflight.dev/dangling/netlify/
- https://www.hackerone.com/blog/guide-subdomain-takeovers-20
- https://github.com/unknown566/netlify-takeover-POC
- https://monish-basaniwal.medium.com/how-i-found-my-first-subdomain-takeover-vulnerability-b7d5c17b61fd
- https://github.com/EdOverflow/can-i-take-over-xyz
---

# netlify-takeover: netlify takeover detection

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ImxTiatGoVfKBcTsYGWI4te9d7vFVTXvLnlnSKHgyw98z_ZMHwRB5Y49T02PojmvhaWW5wSmJeq4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：netlify
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

netlify takeover was detected.

## PoC

```yaml
id: netlify-takeover

info:
  name: netlify takeover detection
  author: 0xPrial,pdteam
  severity: high
  description: netlify takeover was detected.
  reference:
    - https://github.com/EdOverflow/can-i-take-over-xyz/issues/40
    - https://monish-basaniwal.medium.com/how-i-found-my-first-subdomain-takeover-vulnerability-b7d5c17b61fd
    - https://github.com/EdOverflow/can-i-take-over-xyz/pull/289
  metadata:
    max-request: 1
  tags: takeover,netlify,vuln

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
        part: body
        words:
          - "Not Found - Request ID:"
        case-insensitive: true

      - type: word
        part: header
        words:
          - "Netlify"

    extractors:
      - type: dsl
        dsl:
          - cname
# digest: 4a0a0047304502206377577316da5bf698c252943cde7d2ae95f46dd0a6193f688f2d1aef41cba8d02210080f88d213e90feda101980f2d365a3cf16a47408bec989e747dc78dc194aa705:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_netlify-takeover-netlify-takeover-detection.yaml`](../../pocs/2025/2025_netlify-takeover-netlify-takeover-detection.yaml)


## 参考链接

- https://github.com/ping-0day/templates/blob/main/netlify-takeover.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/netlify-takeover.yaml
- https://github.com/EdOverflow/can-i-take-over-xyz/issues/40
- https://subdomainchecker.com/subdomain-takeover/netlify-app
- https://domainpreflight.dev/dangling/netlify/
- https://www.hackerone.com/blog/guide-subdomain-takeovers-20
- https://github.com/unknown566/netlify-takeover-POC
- https://monish-basaniwal.medium.com/how-i-found-my-first-subdomain-takeover-vulnerability-b7d5c17b61fd
- https://github.com/EdOverflow/can-i-take-over-xyz
