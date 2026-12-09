---
title: 'piwigo-installer: Piwigo Installation Page - Exposure'
cve: ''
severity: 高危
type: ''
vendor: piwigo
product: piwigo installer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/piwigo-installer.yaml
biupoc_url: https://poc.biu.life/ti/UuSmqNRyw5hHXdXy4Fv8dB4wDzSxooA-0RPbE-83oQyjAJ4w_iIgW4xDY5CA2Xo9cttC0WtnkC5ox-2CbDJs3TsZ0pB2
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.9.1
- https://github.com/projectdiscovery/nuclei-templates
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/other/piwigo-installer.yaml
---

# piwigo-installer: Piwigo Installation Page - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/UuSmqNRyw5hHXdXy4Fv8dB4wDzSxooA-0RPbE-83oQyjAJ4w_iIgW4xDY5CA2Xo9cttC0WtnkC5ox-2CbDJs3TsZ0pB2) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：piwigo installer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Piwigo is susceptible to the Installation page exposure due to misconfiguration.

## PoC

```yaml
id: piwigo-installer

info:
  name: Piwigo Installation Page - Exposure
  author: DhiyaneshDK
  severity: high
  description: |
    Piwigo is susceptible to the Installation page exposure due to misconfiguration.
  classification:
    cpe: cpe:2.3:a:piwigo:piwigo:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: piwigo
    product: piwigo
    shodan-query: html:"Piwigo" html:"- Installation"
  tags: misconfig,exposure,install,piwigo,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/install.php"

    matchers-condition: and
    matchers:
      - type: regex
        part: body
        regex:
          - 'Piwigo ([0-9.]+) \- Installation'

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100f72d13dfbc1d18b7ed3f67c7a7d05d33fcfa3aeea93cb5e1b032260c80928c4e02206b4c06d26b5d85440e04a0ca153c32b89ccb26db17427965e74b8fffe261a87d:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_piwigo-installer-piwigo-installation-page-exposure.yaml`](../../pocs/2025/2025_piwigo-installer-piwigo-installation-page-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/piwigo-installer.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.9.1
- https://github.com/projectdiscovery/nuclei-templates
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/other/piwigo-installer.yaml
