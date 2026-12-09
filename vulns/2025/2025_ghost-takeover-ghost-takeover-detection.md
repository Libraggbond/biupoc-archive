---
title: 'ghost-takeover: ghost takeover detection'
cve: ''
severity: 高危
type: ''
vendor: ''
product: ghost-takeover
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/ghost-takeover.yaml
biupoc_url: https://poc.biu.life/ti/7sS4HEFEGK8fOCD5UAECH6AVq7sEQf_nurVsCXvT3ikyMslC1xXRuhqDuSOZyGCy3RgbMT-ZJw
references:
- https://s4e.io/tools/ghost-takeover-detection-scanner
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/ghost-takeover.yaml
- https://subdomainchecker.com/subdomain-takeover/ghost
- https://github.com/EdOverflow/can-i-take-over-xyz/issues/89
- https://hackerone.com/reports/368119
- https://www.hackerone.com/blog/guide-subdomain-takeovers-20
- https://github.com/ping-0day/templates/blob/main/ghost-takeover.yaml
- https://techcommunity.microsoft.com/blog/defenderexternalattacksurfacemgmtblog/identify-digital-assets-vulnerable-to-subdomain-takeover/3700773
- https://infosecwriteups.com/day-17-the-ghost-in-the-dns-how-i-turned-a-forgotten-subdomain-into-a-ransomware-vector-f2046a06dcf3
---

# ghost-takeover: ghost takeover detection

> 数据来源：[BiuPoC](https://poc.biu.life/ti/7sS4HEFEGK8fOCD5UAECH6AVq7sEQf_nurVsCXvT3ikyMslC1xXRuhqDuSOZyGCy3RgbMT-ZJw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：ghost-takeover
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

ghost takeover was detected.

## PoC

```yaml
id: ghost-takeover

info:
  name: ghost takeover detection
  author: pdteam
  severity: high
  description: ghost takeover was detected.
  reference:
    - https://github.com/EdOverflow/can-i-take-over-xyz/issues/89
  metadata:
    max-request: 1
  tags: takeover,ghost,vuln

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
        part: header
        words:
          - 'error.ghost.org'
          - 'offline.ghost.org'
        condition: or

      - type: status
        status:
          - 302

    extractors:
      - type: dsl
        dsl:
          - cname
# digest: 490a004630440220329695afc53997db3695bb828fd096788c01356d6de4124531cf44060925bc2602206769f6bc9905088bbafeebe87b8da8bfb4e268c25304f8784c87dbbea0ffbf09:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_ghost-takeover-ghost-takeover-detection.yaml`](../../pocs/2025/2025_ghost-takeover-ghost-takeover-detection.yaml)


## 参考链接

- https://s4e.io/tools/ghost-takeover-detection-scanner
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/ghost-takeover.yaml
- https://subdomainchecker.com/subdomain-takeover/ghost
- https://github.com/EdOverflow/can-i-take-over-xyz/issues/89
- https://hackerone.com/reports/368119
- https://www.hackerone.com/blog/guide-subdomain-takeovers-20
- https://github.com/ping-0day/templates/blob/main/ghost-takeover.yaml
- https://techcommunity.microsoft.com/blog/defenderexternalattacksurfacemgmtblog/identify-digital-assets-vulnerable-to-subdomain-takeover/3700773
- https://infosecwriteups.com/day-17-the-ghost-in-the-dns-how-i-turned-a-forgotten-subdomain-into-a-ransomware-vector-f2046a06dcf3
