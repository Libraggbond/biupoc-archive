---
title: 'dolphin-installer: Dolphin Installer - Exposure'
cve: ''
severity: 高危
type: ''
vendor: boonex
product: Dolphin Installer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/dolphin-installer.yaml
biupoc_url: https://poc.biu.life/ti/_X-9xKMEQkRDj9ogKzbfMsEVaH1HfUU85uXfQRoZPnPjI1Tou3397vQktnOEBLqpcb3CC98GM5Pa6wgs
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/dolphin-installer.yaml
- https://raw.githubusercontent.com/projectdiscovery/nuclei-templates/main/http/misconfiguration/installer/dolphin-installer.yaml
- https://github.com/projectdiscovery/nuclei-templates
- https://www.scribd.com/document/750003702/nykaa
---

# dolphin-installer: Dolphin Installer - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/_X-9xKMEQkRDj9ogKzbfMsEVaH1HfUU85uXfQRoZPnPjI1Tou3397vQktnOEBLqpcb3CC98GM5Pa6wgs) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Dolphin Installer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Dolphin is susceptible to the Installation page exposure due to misconfiguration.

## PoC

```yaml
id: dolphin-installer

info:
  name: Dolphin Installer - Exposure
  author: DhiyaneshDk
  severity: high
  description: Dolphin is susceptible to the Installation page exposure due to misconfiguration.
  classification:
    cpe: cpe:2.3:a:boonex:dolphin:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: boonex
    product: dolphin
    fofa-query: icon_hash="-945121295"
  tags: misconfig,dolphin,install,exposure,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/install.php'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - 'Dolphin Installation'

      - type: status
        status:
          - 200
# digest: 4a0a004730450220564e97b903c61602c28e9eacc36cef56d76994046d52ea2e1038339148d2782b0221009e522fc89cf6dcf14f5aa668c4329b95f96356bb034633cbaf8f113cbf637885:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_dolphin-installer-dolphin-installer-exposure.yaml`](../../pocs/2025/2025_dolphin-installer-dolphin-installer-exposure.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/dolphin-installer.yaml
- https://raw.githubusercontent.com/projectdiscovery/nuclei-templates/main/http/misconfiguration/installer/dolphin-installer.yaml
- https://github.com/projectdiscovery/nuclei-templates
- https://www.scribd.com/document/750003702/nykaa
