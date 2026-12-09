---
title: 'surveysparrow-takeover: SurveySparrow takeover detection'
cve: ''
severity: 高危
type: ''
vendor: ''
product: SurveySparrow
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/surveysparrow-takeover.yaml
biupoc_url: https://poc.biu.life/ti/uZQ9mJuBm9EOlFGfSKXwcHH9drXIl6-kB0kMjy21xaZI47XoL0bbLoOCumEaxUcB3Id74JEsdW4sYhpt3CQJ3dQZ
references:
- https://s4e.io/tools/surveysparrow-takeover-detection-scanner
- https://haqtify.com/writeup/subdomain-takeover-pointing-to-surveysparrow/
- https://github.com/Stratus-Security/Subdominator
- https://www.tenable.com/plugins/was/114146
- https://github.com/InfoSecWarrior/Subdomain-Takeovers
---

# surveysparrow-takeover: SurveySparrow takeover detection

> 数据来源：[BiuPoC](https://poc.biu.life/ti/uZQ9mJuBm9EOlFGfSKXwcHH9drXIl6-kB0kMjy21xaZI47XoL0bbLoOCumEaxUcB3Id74JEsdW4sYhpt3CQJ3dQZ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：SurveySparrow
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

SurveySparrow takeover was detected.

## PoC

```yaml
id: surveysparrow-takeover

info:
  name: SurveySparrow takeover detection
  author: philippedelteil
  severity: high
  description: SurveySparrow takeover was detected.
  reference:
    - https://github.com/EdOverflow/can-i-take-over-xyz/issues/281
  metadata:
    max-request: 1
  tags: takeover,surveysparrow,vuln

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
          - "Account not found."
          - "ouch!"
          - "SurveySparrow"
        condition: and

    extractors:
      - type: dsl
        dsl:
          - cname
# digest: 4a0a00473045022100dbeabe0e5925159accd1db538623fe3477f7a984d49262eb9acac498bed7b49d022076935b83b1340caef427b18d155629d1df065292b840c8b2d1107a83994fbd14:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_surveysparrow-takeover-surveysparrow-takeover-detection.yaml`](../../pocs/2025/2025_surveysparrow-takeover-surveysparrow-takeover-detection.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/surveysparrow-takeover.yaml
- https://s4e.io/tools/surveysparrow-takeover-detection-scanner
- https://haqtify.com/writeup/subdomain-takeover-pointing-to-surveysparrow/
- https://github.com/Stratus-Security/Subdominator
- https://www.tenable.com/plugins/was/114146
- https://github.com/InfoSecWarrior/Subdomain-Takeovers
