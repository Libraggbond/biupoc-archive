---
title: 'smugmug-takeover: Smugmug Takeover Detection'
cve: ''
severity: 高危
type: ''
vendor: ''
product: smugmug
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/smugmug-takeover.yaml
biupoc_url: https://poc.biu.life/ti/3mOxQkOTbi7mXzOgm3PwNChT5M8KKntefXn_Bi7d8jyIu0N0cVXvLvHjhycJmeJwNcmm0zd_bynt
references:
- https://beaglesecurity.com/blog/vulnerability/smugmug-takeover-detection.html
- https://github.com/ping-0day/templates/blob/main/smugmug-takeover.yaml
- https://github.com/EdOverflow/can-i-take-over-xyz/issues/60
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/technologies/smugmug-takeover.yaml
---

# smugmug-takeover: Smugmug Takeover Detection

> 数据来源：[BiuPoC](https://poc.biu.life/ti/3mOxQkOTbi7mXzOgm3PwNChT5M8KKntefXn_Bi7d8jyIu0N0cVXvLvHjhycJmeJwNcmm0zd_bynt) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：smugmug
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Smugmug takeover was detected.

## PoC

```yaml
id: smugmug-takeover

info:
  name: Smugmug Takeover Detection
  author: pdteam
  severity: high
  description: Smugmug takeover was detected.
  reference:
    - https://github.com/EdOverflow/can-i-take-over-xyz/issues/60
  metadata:
    max-request: 1
  tags: takeover,smugmug,vuln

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
          - '{"text":"Page Not Found"'

    extractors:
      - type: dsl
        dsl:
          - cname
# digest: 4a0a0047304502203838d6dd4092849a9cad75ec2d43d9b39bc63c200b5872ef0e7349d3cf688392022100f58fe1335eb47794097c64a45e0b3b0b259ca0e4f1a7f12f9c4eef9bdee0289e:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_smugmug-takeover-smugmug-takeover-detection.yaml`](../../pocs/2025/2025_smugmug-takeover-smugmug-takeover-detection.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/smugmug-takeover.yaml
- https://beaglesecurity.com/blog/vulnerability/smugmug-takeover-detection.html
- https://github.com/ping-0day/templates/blob/main/smugmug-takeover.yaml
- https://github.com/EdOverflow/can-i-take-over-xyz/issues/60
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/technologies/smugmug-takeover.yaml
