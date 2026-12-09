---
title: 'helprace-takeover: Helprace Takeover Detection'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Helprace
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/helprace-takeover.yaml
biupoc_url: https://poc.biu.life/ti/UYSZM7jfLIwPOXaYANK2sR2YRjMHKbw9veDkWafdloawmLx2ceTz1TL2QtMwCmJZ0liycCgZXoaG9e4
references:
- https://github.com/ping-0day/templates/blob/main/helprace-takeover.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/technologies/takeovers/helprace-takeover.yaml
- https://github.com/coffinxp/nuclei-templates/blob/main/detect-all-takeovers.yaml
- https://github.com/projectdiscovery/nuclei-templates/commits?after=2e847841080be609b5ad7d907bf2910ee06af1fe+104
- https://github.com/Elsfa7-110/kenzer-templates
- https://github.com/ping-0day/templates
---

# helprace-takeover: Helprace Takeover Detection

> 数据来源：[BiuPoC](https://poc.biu.life/ti/UYSZM7jfLIwPOXaYANK2sR2YRjMHKbw9veDkWafdloawmLx2ceTz1TL2QtMwCmJZ0liycCgZXoaG9e4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Helprace
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Helprace takeover was detected.

## PoC

```yaml
id: helprace-takeover

info:
  name: Helprace Takeover Detection
  author: pdteam
  severity: high
  description: Helprace takeover was detected.
  reference:
    - https://github.com/EdOverflow/can-i-take-over-xyz/issues/115
  metadata:
    max-request: 1
  tags: takeover,helprace,vuln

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
          - "Alias not configured!"
          - "Admin of this Helprace account needs to set up domain alias"

    extractors:
      - type: dsl
        dsl:
          - cname
# digest: 4a0a0047304502207d44783bfb57693fc819eb959f27a3e004db9ea618b07433e620e39aa18def67022100c9b240176064811b12bbe9b749de7afbcc443f83a9626ae2b60e0504c7560e82:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_helprace-takeover-helprace-takeover-detection.yaml`](../../pocs/2025/2025_helprace-takeover-helprace-takeover-detection.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/helprace-takeover.yaml
- https://github.com/ping-0day/templates/blob/main/helprace-takeover.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/technologies/takeovers/helprace-takeover.yaml
- https://github.com/coffinxp/nuclei-templates/blob/main/detect-all-takeovers.yaml
- https://github.com/projectdiscovery/nuclei-templates/commits?after=2e847841080be609b5ad7d907bf2910ee06af1fe+104
- https://github.com/Elsfa7-110/kenzer-templates
- https://github.com/ping-0day/templates
