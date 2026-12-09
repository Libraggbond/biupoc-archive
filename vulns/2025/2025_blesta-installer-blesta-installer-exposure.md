---
title: 'blesta-installer: Blesta Installer Exposure'
cve: ''
severity: 高危
type: ''
vendor: ''
product: blesta installer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/blesta-installer.yaml
biupoc_url: https://poc.biu.life/ti/n8mTWa6uAjRyJAk6uzncvLwUV-7udBStPOzhaqCzp-xe2bXuWph2mAE-u-zzQwRCeYv4tlYrNF8
references:
- https://www.scribd.com/document/750003702/nykaa
- https://github.com/projectdiscovery/nuclei-templates
- https://docs.blesta.com/installation/
- https://github.com/blesta/install-blesta
- https://www.blesta.com/2026/01/28/security-advisory/
- https://github.com/nullfuzz-pentest/shodan-dorks
- https://github.com/null7xx/shodan-dorks
- https://docs.blesta.com/support/security-advisories/
- https://www.blesta.com/
- https://io.bikegremlin.com/29698/how-to-install-and-configure-blesta/
---

# blesta-installer: Blesta Installer Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/n8mTWa6uAjRyJAk6uzncvLwUV-7udBStPOzhaqCzp-xe2bXuWph2mAE-u-zzQwRCeYv4tlYrNF8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：blesta installer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Blesta is susceptible to the Installation page exposure due to misconfiguration.

## PoC

```yaml
id: blesta-installer

info:
  name: Blesta Installer Exposure
  author: DhiyaneshDk
  severity: high
  description: Blesta is susceptible to the Installation page exposure due to misconfiguration.
  metadata:
    verified: true
    max-request: 1
    shodan-query: html:"Blesta installer"
  tags: misconfig,blesta,install,exposure,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/index.php/install'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - 'Blesta Installer'
          - 'Install via Web Browser'
        condition: and

      - type: word
        part: header
        words:
          - 'text/html'

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100e36af097b7522c8a7a2f2fcd4d36585b88f91801245a2a0b9f7d95f3a42d69a602207b3219a979077923dad4668deba7115b542c939ddb74c59577fc87704a79d62f:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_blesta-installer-blesta-installer-exposure.yaml`](../../pocs/2025/2025_blesta-installer-blesta-installer-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/blesta-installer.yaml
- https://www.scribd.com/document/750003702/nykaa
- https://github.com/projectdiscovery/nuclei-templates
- https://docs.blesta.com/installation/
- https://github.com/blesta/install-blesta
- https://www.blesta.com/2026/01/28/security-advisory/
- https://github.com/nullfuzz-pentest/shodan-dorks
- https://github.com/null7xx/shodan-dorks
- https://docs.blesta.com/support/security-advisories/
- https://www.blesta.com/
- https://io.bikegremlin.com/29698/how-to-install-and-configure-blesta/
