---
title: 'shopware-installer: Shopware Installer'
cve: ''
severity: 高危
type: ''
vendor: shopware
product: shopware installer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/shopware-installer.yaml
biupoc_url: https://poc.biu.life/ti/AHXzjmwtc_9zWwkJtgBLVMiGZLgqjqj28vOgaHAQkiG4SxDF4z2rVta8oazuX21BELU
references:
- https://www.shopware.com/en/download/
- https://docs.shopware.com/en/shopware-6-en/first-steps/installing-shopware-6
- https://github.com/shopware/web-installer
- https://qualimero.com/en/blog/shopware-installation
- https://www.shopware.com/en/news/the-improved-shopware-installer/
- https://github.com/hoppler/shopware_6.5_installer
- https://github.com/FriendsOfShopware/1-file-installer
- https://github.com/shopware/shopware
- https://docs.warden.dev/environments/shopware.html
- https://kenner-soft.com/shopware-6-installation
---

# shopware-installer: Shopware Installer

> 数据来源：[BiuPoC](https://poc.biu.life/ti/AHXzjmwtc_9zWwkJtgBLVMiGZLgqjqj28vOgaHAQkiG4SxDF4z2rVta8oazuX21BELU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：shopware installer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Shopware is susceptible to the Installation page exposure due to misconfiguration.

## PoC

```yaml
id: shopware-installer

info:
  name: Shopware Installer
  author: DhiyaneshDk
  severity: high
  description: Shopware is susceptible to the Installation page exposure due to misconfiguration.
  reference:
    - https://www.shopware.com/en/
  classification:
    cpe: cpe:2.3:a:shopware:shopware:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: shopware
    product: shopware
    fofa-query: title="Installation | Shopware 6"
  tags: misconfig,shopware,install,exposure,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/public/recovery/install/index.php"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - 'Setup | Shopware'
          - 'install'
        condition: and

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100e493d2b8eb6cbd73261cecedc603e7361d83c53a03aeeec20fd87e7910b60b05022028fb9225b4f55f01f743ff0bf8e7db1f6c086b060af24006090040d8a396d0ba:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_shopware-installer-shopware-installer.yaml`](../../pocs/2025/2025_shopware-installer-shopware-installer.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/shopware-installer.yaml
- https://www.shopware.com/en/download/
- https://docs.shopware.com/en/shopware-6-en/first-steps/installing-shopware-6
- https://github.com/shopware/web-installer
- https://qualimero.com/en/blog/shopware-installation
- https://www.shopware.com/en/news/the-improved-shopware-installer/
- https://github.com/hoppler/shopware_6.5_installer
- https://github.com/FriendsOfShopware/1-file-installer
- https://github.com/shopware/shopware
- https://docs.warden.dev/environments/shopware.html
- https://kenner-soft.com/shopware-6-installation
