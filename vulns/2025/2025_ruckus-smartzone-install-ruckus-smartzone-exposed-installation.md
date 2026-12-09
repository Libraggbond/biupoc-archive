---
title: 'ruckus-smartzone-install: Ruckus SmartZone Exposed Installation'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Ruckus SmartZone
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/ruckus-smartzone-install.yaml
biupoc_url: https://poc.biu.life/ti/II3UpnAnS2jUDfARTpXNiwDlY7fD86T6JxRxV7yTyUIxGMJTORHVbetBp8miFAb4ewBkn5FsvluN0Lq2h3J58EBSFbdF6aziLONkwA
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/ruckus-smartzone-install.yaml
- https://www.scribd.com/document/750003702/nykaa
- https://mygit.osfipin.com/release/128888642
- https://support.ruckuswireless.com/documents/2818-virtual-smartzone-quick-setup-guide-vsz
- https://support.ruckuswireless.com/documents/2819-virtual-smartzone-getting-started-guide-vsz
- https://docs.commscope.com/bundle/vSZ-6.1.0-QuickSetupGuide-RevH-20211224/resource/vSZ-6.1.0-QuickSetupGuide-RevH-20211224.pdf
- https://www.youtube.com/watch?v=VWP_SC11Q1U
- https://www.youtube.com/watch?v=hzqlTNlBnHc
- https://www.youtube.com/watch?v=iDlTj8ilPX0
---

# ruckus-smartzone-install: Ruckus SmartZone Exposed Installation

> 数据来源：[BiuPoC](https://poc.biu.life/ti/II3UpnAnS2jUDfARTpXNiwDlY7fD86T6JxRxV7yTyUIxGMJTORHVbetBp8miFAb4ewBkn5FsvluN0Lq2h3J58EBSFbdF6aziLONkwA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Ruckus SmartZone
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ruckus SmartZone is susceptible to the Installation page exposure due to misconfiguration.

## PoC

```yaml
id: ruckus-smartzone-install

info:
  name: Ruckus SmartZone Exposed Installation
  author: ritikchaddha
  severity: high
  description: Ruckus SmartZone is susceptible to the Installation page exposure due to misconfiguration.
  metadata:
    verified: true
    max-request: 1
    shodan-query: html:"Welcome to the Ruckus"
  tags: misconfig,ruckus,smartzone,install,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/adminweb/"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - 'Welcome to the Ruckus'
          - 'Setup Wizard'
        condition: and

      - type: status
        status:
          - 200
# digest: 4b0a00483046022100bc7522a00b6aa1bd185dc8da534fb94c6026442405d03b24a6979dbffb07403b02210096195653f69080db6386f791462ade20ce8ee80befcbf0f3f1a6e732a2119cff:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_ruckus-smartzone-install-ruckus-smartzone-exposed-installation.yaml`](../../pocs/2025/2025_ruckus-smartzone-install-ruckus-smartzone-exposed-installation.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/ruckus-smartzone-install.yaml
- https://www.scribd.com/document/750003702/nykaa
- https://mygit.osfipin.com/release/128888642
- https://support.ruckuswireless.com/documents/2818-virtual-smartzone-quick-setup-guide-vsz
- https://support.ruckuswireless.com/documents/2819-virtual-smartzone-getting-started-guide-vsz
- https://docs.commscope.com/bundle/vSZ-6.1.0-QuickSetupGuide-RevH-20211224/resource/vSZ-6.1.0-QuickSetupGuide-RevH-20211224.pdf
- https://www.youtube.com/watch?v=VWP_SC11Q1U
- https://www.youtube.com/watch?v=hzqlTNlBnHc
- https://www.youtube.com/watch?v=iDlTj8ilPX0
