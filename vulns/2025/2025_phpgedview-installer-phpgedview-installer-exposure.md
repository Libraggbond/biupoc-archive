---
title: 'phpgedview-installer: PhpGedView Installer Exposure'
cve: ''
severity: 高危
type: ''
vendor: phpgedview
product: Php Ged View
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/phpgedview-installer.yaml
biupoc_url: https://poc.biu.life/ti/BZUcCCBYmJbiKu9LzcpAoUAoOf-Jxymf9HdGq-kkp-ea-Cqo0INSV0jKlLdD5AKGVjWBtafME0_3fVm0A-F53twclw
references:
- https://www.scribd.com/document/750003702/nykaa
- https://github.com/projectdiscovery/nuclei-templates/releases/tag/v9.7.2
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.7.2
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/phpgedview-installer.yaml
- http://www.phpgedview.net/installation.php
- https://wiki.phpgedview.net/en/index.php/Installation_Guide_v4.2.x
---

# phpgedview-installer: PhpGedView Installer Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/BZUcCCBYmJbiKu9LzcpAoUAoOf-Jxymf9HdGq-kkp-ea-Cqo0INSV0jKlLdD5AKGVjWBtafME0_3fVm0A-F53twclw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Php Ged View
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

PhpGedView is susceptible to the Installation page exposure due to misconfiguration.

## PoC

```yaml
id: phpgedview-installer

info:
  name: PhpGedView Installer Exposure
  author: ritikchaddha
  severity: high
  description: PhpGedView is susceptible to the Installation page exposure due to misconfiguration.
  classification:
    cpe: cpe:2.3:a:phpgedview:phpgedview:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: phpgedview
    product: phpgedview
    shodan-query: html:"/phpgedview.db"
  tags: misconfig,phpgedview,install,exposure,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/install.php'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - 'Installation Wizard'
          - 'phpgedview'
        condition: and
        case-insensitive: true

      - type: status
        status:
          - 200
# digest: 4b0a00483046022100a1e98358a59daf944a77f6e7b6f29f4e02e61a79134af3f2d5d7a266540816de02210086e67ed8975da27b1df156e34b4626afd719f12479e0441f13e99814883a57d2:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_phpgedview-installer-phpgedview-installer-exposure.yaml`](../../pocs/2025/2025_phpgedview-installer-phpgedview-installer-exposure.yaml)


## 参考链接

- https://www.scribd.com/document/750003702/nykaa
- https://github.com/projectdiscovery/nuclei-templates/releases/tag/v9.7.2
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.7.2
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/phpgedview-installer.yaml
- http://www.phpgedview.net/installation.php
- https://wiki.phpgedview.net/en/index.php/Installation_Guide_v4.2.x
