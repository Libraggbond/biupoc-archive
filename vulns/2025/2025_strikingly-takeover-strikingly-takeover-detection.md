---
title: 'strikingly-takeover: Strikingly Takeover Detection'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Strikingly
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/strikingly-takeover.yaml
biupoc_url: https://poc.biu.life/ti/rjXu631wpgfEGJxrx2sT8EGe-tUBX7VMdE5mtQFkgG2xkrpRXXMheXoPICWeiUdeGq772PeuiKycPZkitg
references:
- https://beaglesecurity.com/blog/vulnerability/strikingly-takeover-detection.html
- https://medium.com/@sherif0x00/takeover-subdomains-pointing-to-strikingly-5e67df80cdfd
- https://s4e.io/tools/strikingly-takeover-detection-scanner
- https://github.com/ping-0day/templates/blob/main/strikingly-takeover.yaml
- https://github.com/EdOverflow/can-i-take-over-xyz/issues/58
- https://github.com/projectdiscovery/nuclei-templates
- https://www.tenable.com/plugins/was/114146
---

# strikingly-takeover: Strikingly Takeover Detection

> 数据来源：[BiuPoC](https://poc.biu.life/ti/rjXu631wpgfEGJxrx2sT8EGe-tUBX7VMdE5mtQFkgG2xkrpRXXMheXoPICWeiUdeGq772PeuiKycPZkitg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Strikingly
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Strikingly takeover was detected.

## PoC

```yaml
id: strikingly-takeover

info:
  name: Strikingly Takeover Detection
  author: pdteam
  severity: high
  description: Strikingly takeover was detected.
  reference:
    - https://medium.com/@sherif0x00/takeover-subdomains-pointing-to-strikingly-5e67df80cdfd
    - https://github.com/EdOverflow/can-i-take-over-xyz/issues/58
  metadata:
    max-request: 1
  tags: takeover,strikingly,vuln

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
          - "But if you're looking to build your own website"
          - "you've come to the right place."
        condition: and

    extractors:
      - type: dsl
        dsl:
          - cname
# digest: 490a00463044022011b1efda71930a3cbd29d577063450a3c9972a58b6928af3f7244b04ee065aaa022012aba216273ba2024ee1457c0724214b8ccaa4264b9174fcdbab0465eb254af8:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_strikingly-takeover-strikingly-takeover-detection.yaml`](../../pocs/2025/2025_strikingly-takeover-strikingly-takeover-detection.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/takeovers/strikingly-takeover.yaml
- https://beaglesecurity.com/blog/vulnerability/strikingly-takeover-detection.html
- https://medium.com/@sherif0x00/takeover-subdomains-pointing-to-strikingly-5e67df80cdfd
- https://s4e.io/tools/strikingly-takeover-detection-scanner
- https://github.com/ping-0day/templates/blob/main/strikingly-takeover.yaml
- https://github.com/EdOverflow/can-i-take-over-xyz/issues/58
- https://github.com/projectdiscovery/nuclei-templates
- https://www.tenable.com/plugins/was/114146
