---
title: 'intercom-takeover: Intercom Takeover Detection'
cve: ''
severity: 高危
type: ''
vendor: ''
product: intercom
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/intercom-takeover.yaml
biupoc_url: https://poc.biu.life/ti/55H-OUsiLEY39FWuphVcCDIGE_tevhd9q3bSlyfYEP4PAZ2Hy2CNyVtTM9aJcrEtxFq1mbJufGakQgw
references:
- https://beaglesecurity.com/blog/vulnerability/intercom-takeover-detection.html
- https://s4e.io/tools/intercom-takeover-detection-scanner
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/intercom-takeover.yaml
- https://github.com/ping-0day/templates/blob/main/intercom-takeover.yaml
---

# intercom-takeover: Intercom Takeover Detection

> 数据来源：[BiuPoC](https://poc.biu.life/ti/55H-OUsiLEY39FWuphVcCDIGE_tevhd9q3bSlyfYEP4PAZ2Hy2CNyVtTM9aJcrEtxFq1mbJufGakQgw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：intercom
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Intercom takeover was detected.

## PoC

```yaml
id: intercom-takeover

info:
  name: Intercom Takeover Detection
  author: pdteam
  severity: high
  description: Intercom takeover was detected.
  reference:
    - https://github.com/EdOverflow/can-i-take-over-xyz/issues/69
  metadata:
    max-request: 1
  tags: takeover,intercom,vuln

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
          - '<h1 class="headline">Uh oh. That page doesn\’t exist.</h1>'
          - 'This page is reserved for artistic dogs.'
        condition: and

    extractors:
      - type: dsl
        dsl:
          - cname
# digest: 4a0a004730450221008cd5fbecf8fd5595a8a86ed39947bea93360539187ea762d75984a17597ba06202204b683531469ce47c19ed7f42496c8d7d64b92fb22182b0b5e3bcedc25249e6ec:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_intercom-takeover-intercom-takeover-detection.yaml`](../../pocs/2025/2025_intercom-takeover-intercom-takeover-detection.yaml)


## 参考链接

- https://beaglesecurity.com/blog/vulnerability/intercom-takeover-detection.html
- https://s4e.io/tools/intercom-takeover-detection-scanner
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/intercom-takeover.yaml
- https://github.com/ping-0day/templates/blob/main/intercom-takeover.yaml
