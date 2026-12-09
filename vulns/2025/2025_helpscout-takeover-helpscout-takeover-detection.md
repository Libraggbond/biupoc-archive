---
title: 'helpscout-takeover: helpscout takeover detection'
cve: ''
severity: 高危
type: ''
vendor: ''
product: helpscout
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/helpscout-takeover.yaml
biupoc_url: https://poc.biu.life/ti/Wo0v10oYMJQymm7PWl817RrZofilqMeNS1Zxyx0s0S3JBdbU9ZYsZ_IsQ75afqEIA7FjzcanhesMaUI
references:
- https://beaglesecurity.com/blog/vulnerability/helpscout-takeover-detection.html
- https://github.com/ping-0day/templates/blob/main/helpscout-takeover.yaml
- https://s4e.io/tools/helpscout-takeover-detection-scanner
- https://labs.detectify.com/writeups/hostile-subdomain-takeover-using-heroku-github-desk-more/
- https://github.com/ping-0day/templates
- https://beaglesecurity.com/blog/web-application-vulnerabilities-index.html
---

# helpscout-takeover: helpscout takeover detection

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Wo0v10oYMJQymm7PWl817RrZofilqMeNS1Zxyx0s0S3JBdbU9ZYsZ_IsQ75afqEIA7FjzcanhesMaUI) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：helpscout
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

helpscout takeover was detected.

## PoC

```yaml
id: helpscout-takeover

info:
  name: helpscout takeover detection
  author: pdteam
  severity: high
  description: helpscout takeover was detected.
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
          - "No settings were found for this company:"

    extractors:
      - type: dsl
        dsl:
          - cname
# digest: 4a0a00473045022100db70a33c3c643520d9c804e8a7a6e4218527d9a2614604776a663dfffd8b660d02204f60b57c0fb1eadae7fb77c423cf142ab6986ad4f9ed52ffb857b757eb815783:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_helpscout-takeover-helpscout-takeover-detection.yaml`](../../pocs/2025/2025_helpscout-takeover-helpscout-takeover-detection.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/helpscout-takeover.yaml
- https://beaglesecurity.com/blog/vulnerability/helpscout-takeover-detection.html
- https://github.com/ping-0day/templates/blob/main/helpscout-takeover.yaml
- https://s4e.io/tools/helpscout-takeover-detection-scanner
- https://labs.detectify.com/writeups/hostile-subdomain-takeover-using-heroku-github-desk-more/
- https://github.com/ping-0day/templates
- https://beaglesecurity.com/blog/web-application-vulnerabilities-index.html
