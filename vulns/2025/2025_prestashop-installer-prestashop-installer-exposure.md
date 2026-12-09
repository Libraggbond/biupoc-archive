---
title: 'prestashop-installer: Prestashop Installer Exposure'
cve: ''
severity: 高危
type: ''
vendor: prestashop
product: prestashop
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/prestashop-installer.yaml
biupoc_url: https://poc.biu.life/ti/t2nVKOX7KsgKf6m8hVBGdMzDGfiMp0EC6PtwZsyFAJ54IfC-q-K6DRjwkcJCmUeTxuO2Xn_Fb2P12AOt
references:
- https://sansec.io/research/prestashop-installer-takeover
- https://www.scribd.com/document/750003702/nykaa
- https://github.com/projectdiscovery/nuclei-templates
---

# prestashop-installer: Prestashop Installer Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/t2nVKOX7KsgKf6m8hVBGdMzDGfiMp0EC6PtwZsyFAJ54IfC-q-K6DRjwkcJCmUeTxuO2Xn_Fb2P12AOt) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：prestashop
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Prestashop is susceptible to the Installation page exposure due to misconfiguration.

## PoC

```yaml
id: prestashop-installer

info:
  name: Prestashop Installer Exposure
  author: tess
  severity: high
  description: Prestashop is susceptible to the Installation page exposure due to misconfiguration.
  classification:
    cpe: cpe:2.3:a:prestashop:prestashop:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: prestashop
    product: prestashop
    shodan-query: title:"PrestaShop Installation Assistant"
  tags: misconfig,prestashop,exposure,install,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/install/index.php'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - '<title>PrestaShop Installation Assistant</title>'
          - '<li>System configuration</li>'
          - '<li>Store installation</li>'
        condition: and

      - type: word
        part: header
        words:
          - "text/html"

      - type: status
        status:
          - 200
# digest: 4a0a0047304502203e2f15cced7989d5bbd9e45bfecb2cd8f3d23f70bbeb555070d0c111172eb71d022100d8e3df6e2b6e79ef25df194c96749d537dacb8161a77064616a0f1b6ef65650f:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_prestashop-installer-prestashop-installer-exposure.yaml`](../../pocs/2025/2025_prestashop-installer-prestashop-installer-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/prestashop-installer.yaml
- https://sansec.io/research/prestashop-installer-takeover
- https://www.scribd.com/document/750003702/nykaa
- https://github.com/projectdiscovery/nuclei-templates
