---
title: 'gohire-takeover: GoHire Takeover Detection'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Gohire
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/gohire-takeover.yaml
biupoc_url: https://poc.biu.life/ti/O_tBWD1w7PUTe9mV-gvPJLjcydDrIQv0IBT2WuC6uQw9JofNWxjFuaKvCedFOWx2EkG08tzHXrI7gw0
references:
- https://www.hackerone.com/blog/guide-subdomain-takeovers-20
- https://github.com/EdOverflow/can-i-take-over-xyz/issues/403
- https://gohire.com/
- https://gohire.io/
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/gohire-takeover.yaml
---

# gohire-takeover: GoHire Takeover Detection

> 数据来源：[BiuPoC](https://poc.biu.life/ti/O_tBWD1w7PUTe9mV-gvPJLjcydDrIQv0IBT2WuC6uQw9JofNWxjFuaKvCedFOWx2EkG08tzHXrI7gw0) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Gohire
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

No description available.

## PoC

```yaml
id: gohire-takeover

info:
  name: GoHire Takeover Detection
  author: philippedelteil
  severity: high
  reference:
    - https://github.com/EdOverflow/can-i-take-over-xyz/issues/403
  metadata:
    max-request: 1
  tags: takeover,gohire,vuln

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
          - 'You may have followed an invalid link or the job you are looking for has been archived'

      - type: status
        status:
          - 404

    extractors:
      - type: dsl
        dsl:
          - cname
# digest: 4a0a004730450221009154dd072ca163878745ff3cf1ed5d1707eb4bb18bc46062fb1512804d3a37a902200914c4e9969c2983ffac4fb881a0c53a0a3ca445aa883cb43b103bdb9d42ed26:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gohire-takeover-gohire-takeover-detection.yaml`](../../pocs/2025/2025_gohire-takeover-gohire-takeover-detection.yaml)


## 参考链接

- https://www.hackerone.com/blog/guide-subdomain-takeovers-20
- https://github.com/EdOverflow/can-i-take-over-xyz/issues/403
- https://gohire.com/
- https://gohire.io/
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/gohire-takeover.yaml
