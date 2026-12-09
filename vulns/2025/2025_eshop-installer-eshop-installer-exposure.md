---
title: 'eshop-installer: EShop Installer Exposure'
cve: ''
severity: 高危
type: ''
vendor: oxid-esales
product: eshop-installer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/eshop-installer.yaml
biupoc_url: https://poc.biu.life/ti/B0_OWoLLuC-rRX5qXBra6ZrGYWv_v4OtKqmwSQArL64DJ9isNMe3_Ei4I5S1Nsigg53I0D-xwlP6
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/oxid-eshop-installer.yaml
- https://s4e.io/tools/oxid-eshop-installation-page-exposure-scanner
---

# eshop-installer: EShop Installer Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/B0_OWoLLuC-rRX5qXBra6ZrGYWv_v4OtKqmwSQArL64DJ9isNMe3_Ei4I5S1Nsigg53I0D-xwlP6) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：eshop-installer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

EShop is susceptible to the Installation page exposure due to misconfiguration.

## PoC

```yaml
id: eshop-installer

info:
  name: EShop Installer Exposure
  author: DhiyaneshDk
  severity: high
  description: EShop is susceptible to the Installation page exposure due to misconfiguration.
  classification:
    cpe: cpe:2.3:a:oxid-esales:eshop:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: oxid-esales
    product: eshop
    shodan-query: html:"eShop Installer"
  tags: misconfig,eshop,install,exposure,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/install/'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - 'eShop Installer'
          - 'Welcome to Installer'
        condition: and

      - type: word
        part: header
        words:
          - 'text/html'

      - type: status
        status:
          - 200
# digest: 490a00463044022048858946049d221cc0d5d11249cadc4f31a9f94bebbc753bfe4fb76eacfa51b1022069b43b6ae96cba659e8157d0a4fb08f74c6c55fafcc2f229ac7f6abefde3a4ea:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_eshop-installer-eshop-installer-exposure.yaml`](../../pocs/2025/2025_eshop-installer-eshop-installer-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/eshop-installer.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/oxid-eshop-installer.yaml
- https://s4e.io/tools/oxid-eshop-installation-page-exposure-scanner
