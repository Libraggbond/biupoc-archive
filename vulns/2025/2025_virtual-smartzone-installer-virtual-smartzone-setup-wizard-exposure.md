---
title: 'virtual-smartzone-installer: Virtual SmartZone Setup Wizard - Exposure'
cve: ''
severity: 高危
type: ''
vendor: ''
product: virtual-smartzone-installer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/virtual-smartzone-installer.yaml
biupoc_url: https://poc.biu.life/ti/k_blIBmDZY6NqrLYHxNtCF_na_A2f8zbpi6a33n7ooNtHb0agUlrTKli0R-2NGylJ3DsrMvjsnLdmyX-8AL5Nhh_GC6SvIFeZu8okfMlopLLGkI3ruM
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.8.8
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/other/virtual-smartzone-installer.yaml
- https://support.ruckuswireless.com/documents/2818-virtual-smartzone-quick-setup-guide-vsz
- https://support.ruckuswireless.com/documents/2819-virtual-smartzone-getting-started-guide-vsz
- https://support.ruckuswireless.com/products/83-virtual-smartzone-vsz
---

# virtual-smartzone-installer: Virtual SmartZone Setup Wizard - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/k_blIBmDZY6NqrLYHxNtCF_na_A2f8zbpi6a33n7ooNtHb0agUlrTKli0R-2NGylJ3DsrMvjsnLdmyX-8AL5Nhh_GC6SvIFeZu8okfMlopLLGkI3ruM) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：virtual-smartzone-installer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Detects exposed Virtual SmartZone Installation page.

## PoC

```yaml
id: virtual-smartzone-installer

info:
  name: Virtual SmartZone Setup Wizard - Exposure
  author: DhiyaneshDK
  severity: high
  description: |
    Detects exposed Virtual SmartZone Installation page.
  reference:
    - https://support.ruckuswireless.com/products/83-virtual-smartzone-vsz
  metadata:
    verified: true
    max-request: 1
    shodan-query: html:"Virtual SmartZone"
  tags: misconfig,install,exposure,virtual-smartzone,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/adminweb/"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "Virtual SmartZone"
          - "Setup Wizard"
        condition: and

      - type: status
        status:
          - 200
# digest: 4a0a0047304502202444a6ebbec48a38450a82280f9099de0a310073f1d76687a908bfcd9362db35022100e3b90c20f6741eae0363c48d9d79fb814dd5c409c493561d8335e307ea52db5d:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_virtual-smartzone-installer-virtual-smartzone-setup-wizard-exposure.yaml`](../../pocs/2025/2025_virtual-smartzone-installer-virtual-smartzone-setup-wizard-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/virtual-smartzone-installer.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.8.8
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/other/virtual-smartzone-installer.yaml
- https://support.ruckuswireless.com/documents/2818-virtual-smartzone-quick-setup-guide-vsz
- https://support.ruckuswireless.com/documents/2819-virtual-smartzone-getting-started-guide-vsz
- https://support.ruckuswireless.com/products/83-virtual-smartzone-vsz
