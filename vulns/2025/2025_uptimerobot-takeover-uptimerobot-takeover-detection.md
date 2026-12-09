---
title: 'uptimerobot-takeover: uptimerobot takeover detection'
cve: ''
severity: 低危
type: ''
vendor: ''
product: uptimerobot
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/uptimerobot-takeover.yaml
biupoc_url: https://poc.biu.life/ti/GD2rN3M1g2kcTiljug1eQiP7GAoGOK9HGeZitN4ohwwCmKSyYiDIbX1iQtXiFCdSdZ69e-ekl1Ckhd5_jQ
references:
- https://s4e.io/tools/uptimerobot-takeover-detection-scanner
- https://github.com/EdOverflow/can-i-take-over-xyz/issues/45
- https://github.com/ping-0day/templates/blob/main/uptimerobot-takeover.yaml
- https://github.com/projectdiscovery/nuclei-templates/issues/7901
- https://hackerone.com/reports/824909
- https://www.reddit.com/r/bugbounty/comments/1hs21kh/uptimerobot_subdomain_takeover/
- https://github.com/ping-0day/templates
- https://uptimerobot.com/blog/domain-hijacking-consequences/
---

# uptimerobot-takeover: uptimerobot takeover detection

> 数据来源：[BiuPoC](https://poc.biu.life/ti/GD2rN3M1g2kcTiljug1eQiP7GAoGOK9HGeZitN4ohwwCmKSyYiDIbX1iQtXiFCdSdZ69e-ekl1Ckhd5_jQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：uptimerobot
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

uptimerobot takeover was detected.

## PoC

```yaml
id: uptimerobot-takeover

info:
  name: uptimerobot takeover detection
  author: pdteam
  severity: low
  description: uptimerobot takeover was detected.
  reference:
    - https://exploit.linuxsec.org/uptimerobot-com-custom-domain-subdomain-takeover/
    - https://github.com/EdOverflow/can-i-take-over-xyz/issues/45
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

      - type: regex
        regex:
          - "^page not found$"

      - type: word
        part: header
        words:
          - "Server: Caddy"
        case-insensitive: true

      - type: status
        status:
          - 404

    extractors:
      - type: dsl
        dsl:
          - cname
# digest: 4a0a00473045022023674162e706140a47757b7a9b344b03111807d27015cdf8fbeeaaf6bbe7b5d3022100e45e4a3ab3c4f7d16a8cb26a1380d0d07afa001c162d53d040435e503691709f:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_uptimerobot-takeover-uptimerobot-takeover-detection.yaml`](../../pocs/2025/2025_uptimerobot-takeover-uptimerobot-takeover-detection.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/uptimerobot-takeover.yaml
- https://s4e.io/tools/uptimerobot-takeover-detection-scanner
- https://github.com/EdOverflow/can-i-take-over-xyz/issues/45
- https://github.com/ping-0day/templates/blob/main/uptimerobot-takeover.yaml
- https://github.com/projectdiscovery/nuclei-templates/issues/7901
- https://hackerone.com/reports/824909
- https://www.reddit.com/r/bugbounty/comments/1hs21kh/uptimerobot_subdomain_takeover/
- https://github.com/ping-0day/templates
- https://uptimerobot.com/blog/domain-hijacking-consequences/
