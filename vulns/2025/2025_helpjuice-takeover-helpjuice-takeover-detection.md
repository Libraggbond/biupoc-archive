---
title: 'helpjuice-takeover: helpjuice takeover detection'
cve: ''
severity: 高危
type: ''
vendor: ''
product: helpjuice
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/helpjuice-takeover.yaml
biupoc_url: https://poc.biu.life/ti/xOsMwja8rJwo6yXpLVsX1Vna_zq__bA6xTfe6kriuJ6F27zSlUt16m0MSSTuclNp5DP3y08OKd36J_8
references:
- https://s4e.io/tools/helpjuice-takeover-detection-scanner
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/helpjuice-takeover.yaml
- https://github.com/ping-0day/templates/blob/main/helpjuice-takeover.yaml
- https://github.com/EdOverflow/can-i-take-over-xyz
- https://pentest-tools.com/docs/tools/subdomain-takeover
- https://www.tenable.com/plugins/was/114146
- https://appcheck-ng.com/subdomain-takeover-audit/
---

# helpjuice-takeover: helpjuice takeover detection

> 数据来源：[BiuPoC](https://poc.biu.life/ti/xOsMwja8rJwo6yXpLVsX1Vna_zq__bA6xTfe6kriuJ6F27zSlUt16m0MSSTuclNp5DP3y08OKd36J_8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：helpjuice
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

helpjuice takeover was detected.

## PoC

```yaml
id: helpjuice-takeover

info:
  name: helpjuice takeover detection
  author: pdteam
  severity: high
  description: helpjuice takeover was detected.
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
          - We could not find what you're looking for.

    extractors:
      - type: dsl
        dsl:
          - cname
# digest: 490a00463044022029a46154e0317eb44db389983c69a686eaff1f09e5f990b6dc366eb4e492e27802205968903af19f7676519ee27b2d3b6e6c515725935e2f0eb7960de4a32840cd84:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_helpjuice-takeover-helpjuice-takeover-detection.yaml`](../../pocs/2025/2025_helpjuice-takeover-helpjuice-takeover-detection.yaml)


## 参考链接

- https://s4e.io/tools/helpjuice-takeover-detection-scanner
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/helpjuice-takeover.yaml
- https://github.com/ping-0day/templates/blob/main/helpjuice-takeover.yaml
- https://github.com/EdOverflow/can-i-take-over-xyz
- https://pentest-tools.com/docs/tools/subdomain-takeover
- https://www.tenable.com/plugins/was/114146
- https://appcheck-ng.com/subdomain-takeover-audit/
