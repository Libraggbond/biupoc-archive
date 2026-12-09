---
title: 'surge-takeover: surge takeover detection'
cve: ''
severity: 高危
type: ''
vendor: ''
product: surge takeover
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/surge-takeover.yaml
biupoc_url: https://poc.biu.life/ti/pv4SDY2jKXF-G76KtBdCkEYOeX_uUXZQ5VxAfFYL4b0xnk6G56SjfsfU36BWmnCdIprGcv44_w
references:
- https://s4e.io/tools/surge-takeover-detection-scanner
- https://github.com/ping-0day/templates/blob/main/surge-takeover.yaml
- https://kresec.medium.com/still-exists-subdomain-takeover-via-surge-sh-2be9f235c33b
- https://github.com/EdOverflow/can-i-take-over-xyz/blob/master/data.json
---

# surge-takeover: surge takeover detection

> 数据来源：[BiuPoC](https://poc.biu.life/ti/pv4SDY2jKXF-G76KtBdCkEYOeX_uUXZQ5VxAfFYL4b0xnk6G56SjfsfU36BWmnCdIprGcv44_w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：surge takeover
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

surge takeover was detected.

## PoC

```yaml
id: surge-takeover

info:
  name: surge takeover detection
  author: pdteam
  severity: high
  description: surge takeover was detected.
  reference:
    - https://github.com/EdOverflow/can-i-take-over-xyz/issues/198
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
          - project not found

      - type: status
        status:
          - 404

    extractors:
      - type: dsl
        dsl:
          - cname
# digest: 4b0a00483046022100c41aefb8b76f18692065d1f45ba5242af385481d1622be2c4038ef8937768521022100895ce7f7cc7f964e01025e3754e3f45b018573b89804f92dea2ae530225deeed:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_surge-takeover-surge-takeover-detection.yaml`](../../pocs/2025/2025_surge-takeover-surge-takeover-detection.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/surge-takeover.yaml
- https://s4e.io/tools/surge-takeover-detection-scanner
- https://github.com/ping-0day/templates/blob/main/surge-takeover.yaml
- https://kresec.medium.com/still-exists-subdomain-takeover-via-surge-sh-2be9f235c33b
- https://github.com/EdOverflow/can-i-take-over-xyz/blob/master/data.json
