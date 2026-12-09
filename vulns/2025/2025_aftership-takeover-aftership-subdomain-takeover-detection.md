---
title: 'aftership-takeover: Aftership - Subdomain Takeover Detection'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Aftership
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/aftership-takeover.yaml
biupoc_url: https://poc.biu.life/ti/yJsZ5f-wy4DhRuPj4mmb3YWD9z7j85CEG9Sstits0rcLD4gIxTNUhhgnHDgfM8r5f0QSaJAaggIC0hc05nxA6ek3rokgpiiQ
references:
- https://s4e.io/tools/aftership-takeover-detection-scanner
- https://www.hackerone.com/blog/guide-subdomain-takeovers-20
- https://github.com/projectdiscovery/nuclei-templates/tree/main/http/takeovers
- https://github.com/0xmaximus/final_freaking_nuclei_templates
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/aftership-takeover.yaml
---

# aftership-takeover: Aftership - Subdomain Takeover Detection

> 数据来源：[BiuPoC](https://poc.biu.life/ti/yJsZ5f-wy4DhRuPj4mmb3YWD9z7j85CEG9Sstits0rcLD4gIxTNUhhgnHDgfM8r5f0QSaJAaggIC0hc05nxA6ek3rokgpiiQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Aftership
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Aftership subdomain takeover was detected.

## PoC

```yaml
id: aftership-takeover

info:
  name: Aftership - Subdomain Takeover Detection
  author: pdteam
  severity: high
  description: Aftership subdomain takeover was detected.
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
          - Oops.</h2><p class="text-muted text-tight">The page you're looking for doesn't exist.

    extractors:
      - type: dsl
        dsl:
          - cname
# digest: 4a0a00473045022021ad56b60506ba9cdbe6c2e18c6ac5c553d9cd5b3d759368ad9a509f97c55b8f022100fe6e50d32a624e0778e47ad9bef112726fcd7e6b0c3e5b2b493878b2a65b14fc:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_aftership-takeover-aftership-subdomain-takeover-detection.yaml`](../../pocs/2025/2025_aftership-takeover-aftership-subdomain-takeover-detection.yaml)


## 参考链接

- https://s4e.io/tools/aftership-takeover-detection-scanner
- https://www.hackerone.com/blog/guide-subdomain-takeovers-20
- https://github.com/projectdiscovery/nuclei-templates/tree/main/http/takeovers
- https://github.com/0xmaximus/final_freaking_nuclei_templates
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/aftership-takeover.yaml
