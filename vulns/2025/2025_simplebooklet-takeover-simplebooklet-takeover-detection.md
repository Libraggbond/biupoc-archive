---
title: 'simplebooklet-takeover: simplebooklet takeover detection'
cve: ''
severity: 高危
type: ''
vendor: ''
product: simplebooklet
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/simplebooklet-takeover.yaml
biupoc_url: https://poc.biu.life/ti/Zec3o36idnCu3RSY2U6xjW_Y2UWsu4ol35IaVj85Q9BzdTqOgSWDu3-aEtQaX2ReKbxCkS_mVApY5-CGEL29mA
references:
- https://beaglesecurity.com/blog/vulnerability/simplebooklet-takeover-detection.html
- https://github.com/ping-0day/templates/blob/main/simplebooklet-takeover.yaml
- https://github.com/ping-0day/templates/blob/main/detect-all-takeovers.yaml
- https://beaglesecurity.com/blog/web-application-vulnerabilities-index.html
- https://www.scworld.com/brief/document-publishing-sites-leveraged-in-phishing-attacks
- https://techcommunity.microsoft.com/blog/defenderexternalattacksurfacemgmtblog/identify-digital-assets-vulnerable-to-subdomain-takeover/3700773
- https://github.com/Stratus-Security/Subdominator
- https://3zz4t.medium.com/subdomain-takeover-vulnerability-and-how-to-find-it-using-a-simple-technique-c359c34960ea
- https://www.threatngsecurity.com/subdomain-takeover-susceptibility-score
- https://projectdiscovery.io/blog/guide-to-dns-takeovers
---

# simplebooklet-takeover: simplebooklet takeover detection

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Zec3o36idnCu3RSY2U6xjW_Y2UWsu4ol35IaVj85Q9BzdTqOgSWDu3-aEtQaX2ReKbxCkS_mVApY5-CGEL29mA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：simplebooklet
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

simplebooklet takeover was detected.

## PoC

```yaml
id: simplebooklet-takeover

info:
  name: simplebooklet takeover detection
  author: pdteam
  severity: high
  description: simplebooklet takeover was detected.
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
          - We can't find this <a href="https://simplebooklet.com

    extractors:
      - type: dsl
        dsl:
          - cname
# digest: 4a0a0047304502206dab2ec1a286203e2106f0e46ba830efee7a6aed83fb9ece0695419beee3debc022100b06ac214be7c95fd56823ca5dd44c97503d850514372d744d6f03e1136c5befc:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_simplebooklet-takeover-simplebooklet-takeover-detection.yaml`](../../pocs/2025/2025_simplebooklet-takeover-simplebooklet-takeover-detection.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/simplebooklet-takeover.yaml
- https://beaglesecurity.com/blog/vulnerability/simplebooklet-takeover-detection.html
- https://github.com/ping-0day/templates/blob/main/simplebooklet-takeover.yaml
- https://github.com/ping-0day/templates/blob/main/detect-all-takeovers.yaml
- https://beaglesecurity.com/blog/web-application-vulnerabilities-index.html
- https://www.scworld.com/brief/document-publishing-sites-leveraged-in-phishing-attacks
- https://techcommunity.microsoft.com/blog/defenderexternalattacksurfacemgmtblog/identify-digital-assets-vulnerable-to-subdomain-takeover/3700773
- https://github.com/Stratus-Security/Subdominator
- https://3zz4t.medium.com/subdomain-takeover-vulnerability-and-how-to-find-it-using-a-simple-technique-c359c34960ea
- https://www.threatngsecurity.com/subdomain-takeover-susceptibility-score
- https://projectdiscovery.io/blog/guide-to-dns-takeovers
