---
title: 'oxid-eshop-installer: Oxid EShop Installer Exposure'
cve: ''
severity: 高危
type: ''
vendor: oxid-esales
product: Oxid EShop Installer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/oxid-eshop-installer.yaml
biupoc_url: https://poc.biu.life/ti/eSZBZkWDPyZaxpPJyk9tT0qQE-bgJbzU0Sz8dBNgojC0PCYKMxMdf4QspV8IDvTX7n119mFJsk12AcwmsjnV5fvo
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/oxid-eshop-installer.yaml
- https://s4e.io/tools/oxid-eshop-installation-page-exposure-scanner
---

# oxid-eshop-installer: Oxid EShop Installer Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/eSZBZkWDPyZaxpPJyk9tT0qQE-bgJbzU0Sz8dBNgojC0PCYKMxMdf4QspV8IDvTX7n119mFJsk12AcwmsjnV5fvo) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Oxid EShop Installer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Oxid EShop is susceptible to the Installation page exposure due to misconfiguration.

## PoC

```yaml
id: oxid-eshop-installer

info:
  name: Oxid EShop Installer Exposure
  author: ritikchaddha
  severity: high
  description: Oxid EShop is susceptible to the Installation page exposure due to misconfiguration.
  classification:
    cpe: cpe:2.3:a:oxid-esales:eshop:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: oxid-esales
    product: eshop
    shodan-query: title:"OXID eShop installation"
  tags: misconfig,oxid,eshop,install,exposure,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/Setup/index.php/'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - 'OXID eShop installation'
          - 'System Requirements'
        condition: and

      - type: status
        status:
          - 200
# digest: 490a0046304402204ca807bb4dded054a0d81bc0dc254e8133f3a6fabfefcd4b18f20c9076f593d8022007e723952dc39023aac9f1a7f432c3accffc0528978b383893b375887334129b:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_oxid-eshop-installer-oxid-eshop-installer-exposure.yaml`](../../pocs/2025/2025_oxid-eshop-installer-oxid-eshop-installer-exposure.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/oxid-eshop-installer.yaml
- https://s4e.io/tools/oxid-eshop-installation-page-exposure-scanner
