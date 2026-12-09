---
title: 'uservoice-takeover: Uservoice Takeover Detection'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Uservoice
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/uservoice-takeover.yaml
biupoc_url: https://poc.biu.life/ti/qosw1E3_DhGAtPuqnUPVZOP67goKlJyWhg3EyDtMZNOR0IBfjzchib2kp2CiYRXlBuN8Y7Q8bBlw3X_-
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/uservoice-takeover.yaml
- https://hackerone.com/reports/269109
- https://github.com/EdOverflow/can-i-take-over-xyz/issues/163
- https://pentest-tools.com/docs/tools/subdomain-takeover
- https://appcheck-ng.com/subdomain-takeover-audit/
- https://techcommunity.microsoft.com/blog/defenderexternalattacksurfacemgmtblog/identify-digital-assets-vulnerable-to-subdomain-takeover/3700773
---

# uservoice-takeover: Uservoice Takeover Detection

> 数据来源：[BiuPoC](https://poc.biu.life/ti/qosw1E3_DhGAtPuqnUPVZOP67goKlJyWhg3EyDtMZNOR0IBfjzchib2kp2CiYRXlBuN8Y7Q8bBlw3X_-) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Uservoice
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Uservoice takeover was detected.

## PoC

```yaml
id: uservoice-takeover

info:
  name: Uservoice Takeover Detection
  author: MiryangJung
  severity: high
  description: Uservoice takeover was detected.
  reference:
    - https://github.com/EdOverflow/can-i-take-over-xyz/issues/163
    - https://hackerone.com/reports/269109
  metadata:
    max-request: 1
  tags: takeover,uservoice,hackerone,vuln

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
          - "This UserVoice subdomain is currently available!"

    extractors:
      - type: dsl
        dsl:
          - cname
# digest: 490a00463044022025c1289b96f2057785f0d7e17b7c9c3ac1cea4ec0f06f196e31fbea7c96311b1022028c3e21793fdeeb22c8ea59771e6ea75a43c088bd03de12685ad29b7be71e1d9:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_uservoice-takeover-uservoice-takeover-detection.yaml`](../../pocs/2025/2025_uservoice-takeover-uservoice-takeover-detection.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/uservoice-takeover.yaml
- https://hackerone.com/reports/269109
- https://github.com/EdOverflow/can-i-take-over-xyz/issues/163
- https://pentest-tools.com/docs/tools/subdomain-takeover
- https://appcheck-ng.com/subdomain-takeover-audit/
- https://techcommunity.microsoft.com/blog/defenderexternalattacksurfacemgmtblog/identify-digital-assets-vulnerable-to-subdomain-takeover/3700773
