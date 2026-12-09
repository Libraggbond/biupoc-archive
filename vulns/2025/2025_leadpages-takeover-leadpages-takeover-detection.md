---
title: 'leadpages-takeover: Leadpages takeover detection'
cve: ''
severity: 高危
type: ''
vendor: ''
product: leadpages
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/leadpages-takeover.yaml
biupoc_url: https://poc.biu.life/ti/QSdj3SSTd6PAwevEVZ1KjUA2wTaAD1zXo4WbAQlvHT8bF8v9pGz6OCbM2L656Cb8E_JTIzVpm9ZcGlE
references:
- https://s4e.io/tools/leadpages-takeover-detection-scanner
- https://github.com/EdOverflow/can-i-take-over-xyz/issues/166
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/leadpages-takeover.yaml
- https://www.youtube.com/watch?v=HRFplefT46U
- https://subdosec.vulnshot.com/result/undetected?page=47379
- https://blog.detectify.com/product-updates/3x-more-subdomain-takeovers-now-discovered/
---

# leadpages-takeover: Leadpages takeover detection

> 数据来源：[BiuPoC](https://poc.biu.life/ti/QSdj3SSTd6PAwevEVZ1KjUA2wTaAD1zXo4WbAQlvHT8bF8v9pGz6OCbM2L656Cb8E_JTIzVpm9ZcGlE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：leadpages
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Leadpages takeover was detected.

## PoC

```yaml
id: leadpages-takeover

info:
  name: Leadpages takeover detection
  author: philippedelteil,mielverkerken
  severity: high
  description: Leadpages takeover was detected.
  reference:
    - https://www.youtube.com/watch?v=HRFplefT46U
    - https://github.com/EdOverflow/can-i-take-over-xyz/issues/166
    - https://github.com/PushpenderIndia/subdover/issues/2
  metadata:
    max-request: 1
  tags: takeover,leadpages,vuln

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
          - <h2 class="lp-headline text-align-center subhead">This page couldn't be found, so let's get you turned around!</h2>
          - "The page you're looking for may have moved."
          - "Double check that you have the right web address and give it another go!"
        condition: or

    extractors:
      - type: dsl
        dsl:
          - cname
# digest: 4b0a00483046022100bc0967df6b5a6e5ef39c64ad4449310e75f311f57a49da8fe19bb0971f54e02d022100c6dfc5f4fba341aab0e37b55863603bbefa2e875cd5200fa1cae2ab171fb56ca:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_leadpages-takeover-leadpages-takeover-detection.yaml`](../../pocs/2025/2025_leadpages-takeover-leadpages-takeover-detection.yaml)


## 参考链接

- https://s4e.io/tools/leadpages-takeover-detection-scanner
- https://github.com/EdOverflow/can-i-take-over-xyz/issues/166
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/leadpages-takeover.yaml
- https://www.youtube.com/watch?v=HRFplefT46U
- https://subdosec.vulnshot.com/result/undetected?page=47379
- https://blog.detectify.com/product-updates/3x-more-subdomain-takeovers-now-discovered/
