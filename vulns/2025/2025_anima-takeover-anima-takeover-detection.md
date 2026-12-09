---
title: 'anima-takeover: Anima Takeover Detection'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Anima Takeover
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/anima-takeover.yaml
biupoc_url: https://poc.biu.life/ti/K0eQfyuGzVhd6dZ4WxeSuzNCfJ3Z1yyaEK7HyKRnEE2M6XwtsuAyKCdn8x0vHEE-LZfyzYReffc
references:
- https://beaglesecurity.com/blog/vulnerability/anima-takeover-detection.html
- https://github.com/ping-0day/templates/blob/main/anima-takeover.yaml
- https://s4e.io/tools/anima-takeover-detection-scanner
- https://www.tenable.com/plugins/was/114146
- https://www.upguard.com/releases/helping-you-manage-in-app-and-email-notifications
---

# anima-takeover: Anima Takeover Detection

> 数据来源：[BiuPoC](https://poc.biu.life/ti/K0eQfyuGzVhd6dZ4WxeSuzNCfJ3Z1yyaEK7HyKRnEE2M6XwtsuAyKCdn8x0vHEE-LZfyzYReffc) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Anima Takeover
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Anima takeover was detected.

## PoC

```yaml
id: anima-takeover

info:
  name: Anima Takeover Detection
  author: pdteam
  severity: high
  description: Anima takeover was detected.
  reference:
    - https://github.com/EdOverflow/can-i-take-over-xyz/issues/126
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
          - "If this is your website and you've just created it, try refreshing in a minute"

    extractors:
      - type: dsl
        dsl:
          - cname
# digest: 4b0a00483046022100dd6698429de07aa6a17cd292f2733e2cbaefb38b5337e8a66f0d748349233095022100c842f1977b463fab0de4d522c36ebd9f8ebcfc0f1af77544a9d46e143ccb8d47:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_anima-takeover-anima-takeover-detection.yaml`](../../pocs/2025/2025_anima-takeover-anima-takeover-detection.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/anima-takeover.yaml
- https://beaglesecurity.com/blog/vulnerability/anima-takeover-detection.html
- https://github.com/ping-0day/templates/blob/main/anima-takeover.yaml
- https://s4e.io/tools/anima-takeover-detection-scanner
- https://www.tenable.com/plugins/was/114146
- https://www.upguard.com/releases/helping-you-manage-in-app-and-email-notifications
