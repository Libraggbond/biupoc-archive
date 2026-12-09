---
title: 'spa-cart-installer: SPA Cart - Installer'
cve: ''
severity: 高危
type: ''
vendor: spa-cart
product: SPA Cart
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/spa-cart-installer.yaml
biupoc_url: https://poc.biu.life/ti/APJni182aYk0p-MqK9Is4VNK11QIMtYIojSXlFif-5_xiwcjHo79Bs2MdWOwGPb4BxJQR8K30Pc
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/spa-cart-installer.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.6.5
- https://github.com/projectdiscovery/nuclei-templates
---

# spa-cart-installer: SPA Cart - Installer

> 数据来源：[BiuPoC](https://poc.biu.life/ti/APJni182aYk0p-MqK9Is4VNK11QIMtYIojSXlFif-5_xiwcjHo79Bs2MdWOwGPb4BxJQR8K30Pc) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：SPA Cart
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

SPA Cart installer was found.

## PoC

```yaml
id: spa-cart-installer

info:
  name: SPA Cart - Installer
  author: pussycat0x
  severity: high
  description: SPA Cart  installer was found.
  reference:
    - https://spa-cart.com/
  classification:
    cpe: cpe:2.3:a:spa-cart:spa-cart:*:*:*:*:*:*:*:*
  metadata:
    max-request: 1
    vendor: spa-cart
    product: spa-cart
    fofa-query: title="SPA Cart Installation"
  tags: spa-cart,exposure,installer,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/install/"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "<title>SPA Cart Installation</title>"
          - "PHP Version"
        condition: and

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100aa9877feff937f8db76a997d17becdd7a47b51c4ca0e5077c6899533d4d8510f02207e7bf20449f1c6d105610234e36ca6837df9d448f8242f71f7e4bed526a41376:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_spa-cart-installer-spa-cart-installer.yaml`](../../pocs/2025/2025_spa-cart-installer-spa-cart-installer.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/spa-cart-installer.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.6.5
- https://github.com/projectdiscovery/nuclei-templates
