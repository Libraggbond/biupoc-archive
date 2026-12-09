---
title: 'bravia-signage: BRAVIA Signage - Exposure'
cve: ''
severity: 中危
type: ''
vendor: ''
product: BRAVIA Signage
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/bravia-signage.yaml
biupoc_url: https://poc.biu.life/ti/iJ25LAbqbkWZLrml5gUQDdIfYtSKka2j8mxdodHzzb-_k_5K7rbd4-VouVN-ZQ9BsTPeuU43Zr701ciW
references:
- https://s4e.io/tools/bravia-signage-exposure-scanner
- https://pro.sony/ue_US/products/display-software/bravia-signage-free
- https://pro-bravia.sony.net/software-solutions/bravia-signage-free/
- https://pro-bravia.sony.net/wp-content/uploads/2026/02/BRAVIASignageFree_UserGuide_zhs.pdf
- https://www.youtube.com/watch?v=PPEjWv14yFc
- https://www.synology.com/dsm/packages/Sony_BraviaSignage
- https://signagelive.com/everything-you-need-to-know-about-sony-bravia-for-digital-signage/
- https://pro.sony/ue_US/products/pro-displays
---

# bravia-signage: BRAVIA Signage - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/iJ25LAbqbkWZLrml5gUQDdIfYtSKka2j8mxdodHzzb-_k_5K7rbd4-VouVN-ZQ9BsTPeuU43Zr701ciW) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：BRAVIA Signage
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Bravia Signage is exposed.

## PoC

```yaml
id: bravia-signage

info:
  name: BRAVIA Signage - Exposure
  author: DhiyaneshDK
  severity: medium
  description: Bravia Signage is exposed.
  reference:
    - https://twitter.com/WhiteOakSec/status/1667197552461004800
    - https://www.whiteoaksecurity.com/blog/sony-bravia-remote-code-execution-disclosure/
  metadata:
    verified: "true"
    max-request: 1
    shodan-query: title:"BRAVIA Signage"
  tags: misconfig,exposure,bravia,sony,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/#/settings"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "BRAVIA Signage"

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100c0f7e7eac73537bb34b1919eaa7d513f91c7f921fdd44985ffad67793dafb528022017a95a3dc923921240a4b5e3c7da0de5f8ec909471f0295a27ef597f10fe51a5:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_bravia-signage-bravia-signage-exposure.yaml`](../../pocs/2025/2025_bravia-signage-bravia-signage-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/bravia-signage.yaml
- https://s4e.io/tools/bravia-signage-exposure-scanner
- https://pro.sony/ue_US/products/display-software/bravia-signage-free
- https://pro-bravia.sony.net/software-solutions/bravia-signage-free/
- https://pro-bravia.sony.net/wp-content/uploads/2026/02/BRAVIASignageFree_UserGuide_zhs.pdf
- https://www.youtube.com/watch?v=PPEjWv14yFc
- https://www.synology.com/dsm/packages/Sony_BraviaSignage
- https://signagelive.com/everything-you-need-to-know-about-sony-bravia-for-digital-signage/
- https://pro.sony/ue_US/products/pro-displays
