---
title: 'airee-takeover: Airee Takeover Detection'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Airee Takeover
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/airee-takeover.yaml
biupoc_url: https://poc.biu.life/ti/s8oM2xK7F53yND6sTCd4nFJ2RKvm3VYHFKb_bR3Q5A2xvOkwaI_EyFcwK9AyxS7PavYnHFN8IG4
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/airee-takeover.yaml
- https://github.com/EdOverflow/can-i-take-over-xyz/issues/104
- https://github.com/0xmaximus/final_freaking_nuclei_templates/blob/main/airee-takeover.yaml
- https://blacklanternsecurity.github.io/bbot/1.x/modules/nuclei/
- https://github.com/EdOverflow/can-i-take-over-xyz
- https://github.com/InfoSecWarrior/Subdomain-Takeovers
---

# airee-takeover: Airee Takeover Detection

> 数据来源：[BiuPoC](https://poc.biu.life/ti/s8oM2xK7F53yND6sTCd4nFJ2RKvm3VYHFKb_bR3Q5A2xvOkwaI_EyFcwK9AyxS7PavYnHFN8IG4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Airee Takeover
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Airee takeover was detected.

## PoC

```yaml
id: airee-takeover

info:
  name: Airee Takeover Detection
  author: pdteam
  severity: high
  description: Airee takeover was detected.
  reference:
    - https://github.com/EdOverflow/can-i-take-over-xyz/issues/104
  metadata:
    max-request: 1
  tags: takeover,airee,vuln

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
        name: airee
        words:
          - 'Ошибка 402. Сервис Айри.рф не оплачен'

    extractors:
      - type: dsl
        dsl:
          - cname
# digest: 4a0a00473045022100e0955bb8749720e8a004bf0f082306cd75b3eea347521cd80d45cbb8c7576fcc022003769b75b2121c9a452c4fbc1048a7c49549c87d2ee0764bd2b00fc6b7406abf:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_airee-takeover-airee-takeover-detection.yaml`](../../pocs/2025/2025_airee-takeover-airee-takeover-detection.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/airee-takeover.yaml
- https://github.com/EdOverflow/can-i-take-over-xyz/issues/104
- https://github.com/0xmaximus/final_freaking_nuclei_templates/blob/main/airee-takeover.yaml
- https://blacklanternsecurity.github.io/bbot/1.x/modules/nuclei/
- https://github.com/EdOverflow/can-i-take-over-xyz
- https://github.com/InfoSecWarrior/Subdomain-Takeovers
