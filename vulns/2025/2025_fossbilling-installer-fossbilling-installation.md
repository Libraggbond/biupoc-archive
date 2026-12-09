---
title: 'fossbilling-installer: FOSSBilling - Installation'
cve: ''
severity: 高危
type: ''
vendor: fossbilling
product: FOSSBilling
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/fossbilling-installer.yaml
biupoc_url: https://poc.biu.life/ti/xqNm9kFJqx6e06rP2ANHNpL2Z3Gy1GAP7Ttcp5YE4SY85gXh7qXWZY0fjIGAJPeSQPucg0ZBNA8k6zy4Mmk72A
references:
- https://fossbilling.org/docs/getting-started/installation
- https://fossbilling.org/downloads
- https://fossbilling.org/docs/getting-started
- https://github.com/FOSSBilling/FOSSBilling
- https://www.howtoforge.com/how-to-install-fossbilling-on-debian-11/
- https://fossbilling.org/docs/getting-started/docker
- https://clients.flashostinger.com/install/
- https://support.netim.com/en/docs/fossbilling/download-and-installation
- https://www.youtube.com/watch?v=wFBs4PajPZM
- https://www.youtube.com/watch?v=We9AAYk-deU
---

# fossbilling-installer: FOSSBilling - Installation

> 数据来源：[BiuPoC](https://poc.biu.life/ti/xqNm9kFJqx6e06rP2ANHNpL2Z3Gy1GAP7Ttcp5YE4SY85gXh7qXWZY0fjIGAJPeSQPucg0ZBNA8k6zy4Mmk72A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：FOSSBilling
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

FOSSBilling installation dashboard has been detected.

## PoC

```yaml
id: fossbilling-installer

info:
  name: FOSSBilling - Installation
  author: ritikchaddha
  severity: high
  description: |
    FOSSBilling installation dashboard has been detected.
  classification:
    cpe: cpe:2.3:a:fossbilling:fossbilling:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: fossbilling
    product: fossbilling
    shodan-query: title:"FOSSBilling"
  tags: fossbilling,install,misconfig,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/install/install.php'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "<title>FOSSBilling setup"
          - '<title>FOSSBilling Installation'
        condition: or

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100bcd0ce1f70c7c4b2c1db9236710d72e4d4116388ee05941f3af97c2e1f346a7902200c1b1662f2a57bd9ecdc75d36bb6d777f5a8d99d2ec97b23d6981d7c37cf8fdf:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_fossbilling-installer-fossbilling-installation.yaml`](../../pocs/2025/2025_fossbilling-installer-fossbilling-installation.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/fossbilling-installer.yaml
- https://fossbilling.org/docs/getting-started/installation
- https://fossbilling.org/downloads
- https://fossbilling.org/docs/getting-started
- https://github.com/FOSSBilling/FOSSBilling
- https://www.howtoforge.com/how-to-install-fossbilling-on-debian-11/
- https://fossbilling.org/docs/getting-started/docker
- https://clients.flashostinger.com/install/
- https://support.netim.com/en/docs/fossbilling/download-and-installation
- https://www.youtube.com/watch?v=wFBs4PajPZM
- https://www.youtube.com/watch?v=We9AAYk-deU
