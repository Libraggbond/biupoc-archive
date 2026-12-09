---
title: 'getresponse-takeover: Getresponse Takeover Detection'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Getresponse
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/getresponse-takeover.yaml
biupoc_url: https://poc.biu.life/ti/Kq21tHTkH_hect4Ezu_XrocJs64L6IUcl237L7KHZZ0boKwzPsFhRI6Yi1FJDyRPugoMhmgVMlRsViut9uw
references:
- https://beaglesecurity.com/blog/vulnerability/getresponse-takeover-detection.html
- https://github.com/ping-0day/templates/blob/main/getresponse-takeover.yaml
- https://github.com/EdOverflow/can-i-take-over-xyz/issues/235
- https://www.tenable.com/plugins/was/114146
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/technologies/takeovers/getresponse-takeover.yaml
- https://techcommunity.microsoft.com/blog/defenderexternalattacksurfacemgmtblog/identify-digital-assets-vulnerable-to-subdomain-takeover/3700773
- https://github.com/coffinxp/nuclei-templates/blob/main/detect-all-takeovers.yaml
---

# getresponse-takeover: Getresponse Takeover Detection

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Kq21tHTkH_hect4Ezu_XrocJs64L6IUcl237L7KHZZ0boKwzPsFhRI6Yi1FJDyRPugoMhmgVMlRsViut9uw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Getresponse
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Getresponse takeover was detected.

## PoC

```yaml
id: getresponse-takeover

info:
  name: Getresponse Takeover Detection
  author: pdteam
  severity: high
  description: Getresponse takeover was detected.
  reference:
    - https://github.com/EdOverflow/can-i-take-over-xyz/issues/235
  metadata:
    max-request: 1
  tags: takeover,getresponse,vuln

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
          - 'With GetResponse Landing Pages, lead generation has never been easier'

    extractors:
      - type: dsl
        dsl:
          - cname
# digest: 4a0a004730450221008a447500547f30e2e4b05af591e2e39b06d3ba64321cb40ab2959fbdbe6c399d022056096d2e6720beb2fd120d9e59ec24a3914f2379ad1a310f530a0fe266af006b:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_getresponse-takeover-getresponse-takeover-detection.yaml`](../../pocs/2025/2025_getresponse-takeover-getresponse-takeover-detection.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/getresponse-takeover.yaml
- https://beaglesecurity.com/blog/vulnerability/getresponse-takeover-detection.html
- https://github.com/ping-0day/templates/blob/main/getresponse-takeover.yaml
- https://github.com/EdOverflow/can-i-take-over-xyz/issues/235
- https://www.tenable.com/plugins/was/114146
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/technologies/takeovers/getresponse-takeover.yaml
- https://techcommunity.microsoft.com/blog/defenderexternalattacksurfacemgmtblog/identify-digital-assets-vulnerable-to-subdomain-takeover/3700773
- https://github.com/coffinxp/nuclei-templates/blob/main/detect-all-takeovers.yaml
