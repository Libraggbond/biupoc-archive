---
title: 'canny-takeover: Canny Takeover Detection'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Canny Takeover
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/canny-takeover.yaml
biupoc_url: https://poc.biu.life/ti/T9IzjYxYKlZiIpPBS6qxLsbu2_acFbWEvred_vw_Dbbs7vVNWUJX9NPZ0m4bu8R-6GZpgLJIFq0
references:
- https://s4e.io/tools/canny-takeover-detection-scanner
- https://github.com/EdOverflow/can-i-take-over-xyz/issues/114
- https://github.com/EdOverflow/can-i-take-over-xyz
- https://github.com/Stratus-Security/Subdominator
---

# canny-takeover: Canny Takeover Detection

> 数据来源：[BiuPoC](https://poc.biu.life/ti/T9IzjYxYKlZiIpPBS6qxLsbu2_acFbWEvred_vw_Dbbs7vVNWUJX9NPZ0m4bu8R-6GZpgLJIFq0) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Canny Takeover
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Canny takeover was detected.

## PoC

```yaml
id: canny-takeover

info:
  name: Canny Takeover Detection
  author: pdteam
  severity: high
  description: Canny takeover was detected.
  reference:
    - https://github.com/EdOverflow/can-i-take-over-xyz/issues/114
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
          - 'Company Not Found'
          - 'There is no such company. Did you enter the right URL?'
        condition: and

    extractors:
      - type: dsl
        dsl:
          - cname
# digest: 4a0a00473045022061c1efac5cb5996750490b3608756592535d0517d96d5ed5b94fbc983974ecf6022100c0bd799c000902b2cf440a3f0bb9e209d1738ad4cd747a4e1c3aa7b7c34acd52:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_canny-takeover-canny-takeover-detection.yaml`](../../pocs/2025/2025_canny-takeover-canny-takeover-detection.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/canny-takeover.yaml
- https://s4e.io/tools/canny-takeover-detection-scanner
- https://github.com/EdOverflow/can-i-take-over-xyz/issues/114
- https://github.com/EdOverflow/can-i-take-over-xyz
- https://github.com/Stratus-Security/Subdominator
