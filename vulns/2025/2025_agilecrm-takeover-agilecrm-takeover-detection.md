---
title: 'agilecrm-takeover: AgileCRM Takeover Detection'
cve: ''
severity: 高危
type: ''
vendor: ''
product: agilecrm takeover
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/agilecrm-takeover.yaml
biupoc_url: https://poc.biu.life/ti/Qska42FxnJzEouTXapAYjxQi88KiBwglgj9rn3jSpyf881h0ct0J1GiHSQz9-eSMRrJ5hQtflsfYDx4r8_0
references:
- https://beaglesecurity.com/blog/vulnerability/agilecrm-takeover-detection.html
- https://s4e.io/tools/agilecrm-takeover-detection-scanner
- https://github.com/ping-0day/templates/blob/main/agilecrm-takeover.yaml
- https://www.hackerone.com/blog/guide-subdomain-takeovers-20
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/agilecrm-takeover.yaml
- https://www.youtube.com/watch?v=ttRkftC99Vk
---

# agilecrm-takeover: AgileCRM Takeover Detection

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Qska42FxnJzEouTXapAYjxQi88KiBwglgj9rn3jSpyf881h0ct0J1GiHSQz9-eSMRrJ5hQtflsfYDx4r8_0) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：agilecrm takeover
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

agilecrm subdomain takeover was detected.

## PoC

```yaml
id: agilecrm-takeover

info:
  name: AgileCRM Takeover Detection
  author: pdteam
  severity: high
  description: agilecrm subdomain takeover was detected.
  reference:
    - https://github.com/EdOverflow/can-i-take-over-xyz/issues/145
  metadata:
    max-request: 1
  tags: takeover,agilecrm,vuln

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
          - Sorry, this page is no longer available.

    extractors:
      - type: dsl
        dsl:
          - cname
# digest: 4a0a00473045022063430fd1b21a023165ee8882e8538e0a08ad8296c36331b4f919f3ef7350f070022100d92b5b883c8a12befe36f07848760ec4286b206af2783687b6a3e8a9520d43e0:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_agilecrm-takeover-agilecrm-takeover-detection.yaml`](../../pocs/2025/2025_agilecrm-takeover-agilecrm-takeover-detection.yaml)


## 参考链接

- https://beaglesecurity.com/blog/vulnerability/agilecrm-takeover-detection.html
- https://s4e.io/tools/agilecrm-takeover-detection-scanner
- https://github.com/ping-0day/templates/blob/main/agilecrm-takeover.yaml
- https://www.hackerone.com/blog/guide-subdomain-takeovers-20
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/agilecrm-takeover.yaml
- https://www.youtube.com/watch?v=ttRkftC99Vk
