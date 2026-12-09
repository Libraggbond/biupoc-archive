---
title: 'mautic-installer: Mautic Installer Exposure'
cve: ''
severity: 高危
type: ''
vendor: acquia
product: mautic installer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/mautic-installer.yaml
biupoc_url: https://poc.biu.life/ti/sF6Ubv1tJNVBRV6KTHUKKl974JQDeRSt-9D3ngwXGESRbOTH_hkJyXK-jpveCPTQuW1HPr-iMbhM
references:
- https://www.scribd.com/document/750003702/nykaa
- https://github.com/projectdiscovery/nuclei-templates
- https://github.com/dhiyaneshdk
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/
- https://docs.mautic.org/en/4.x/getting_started/how_to_install_mautic.html
---

# mautic-installer: Mautic Installer Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/sF6Ubv1tJNVBRV6KTHUKKl974JQDeRSt-9D3ngwXGESRbOTH_hkJyXK-jpveCPTQuW1HPr-iMbhM) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：mautic installer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Mautic is susceptible to the Installation page exposure due to misconfiguration.

## PoC

```yaml
id: mautic-installer

info:
  name: Mautic Installer Exposure
  author: DhiyaneshDk
  severity: high
  description: Mautic is susceptible to the Installation page exposure due to misconfiguration.
  classification:
    cpe: cpe:2.3:a:acquia:mautic:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: acquia
    product: mautic
    shodan-query: html:"Mautic Installation"
  tags: misconfig,mautic,install,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/installer'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - 'Mautic Installation - Environment Check'
          - 'Ready to Install!'
        condition: and

      - type: word
        part: header
        words:
          - "text/html"

      - type: status
        status:
          - 200
# digest: 4a0a00473045022075fbfa7d840004418fd685faf3c115c55268a44e5699225f4d6527aacc2d86fb022100914032f6a0b19e50ac41544aade55cba4f192180c506585f96acd9a02167d02d:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_mautic-installer-mautic-installer-exposure.yaml`](../../pocs/2025/2025_mautic-installer-mautic-installer-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/mautic-installer.yaml
- https://www.scribd.com/document/750003702/nykaa
- https://github.com/projectdiscovery/nuclei-templates
- https://github.com/dhiyaneshdk
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/
- https://docs.mautic.org/en/4.x/getting_started/how_to_install_mautic.html
