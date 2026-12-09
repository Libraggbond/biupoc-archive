---
title: 'bitrix24-installer: Bitrix24 Installation Exposure'
cve: ''
severity: 高危
type: ''
vendor: bitrix24
product: bitrix24
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/bitrix24-installer.yaml
biupoc_url: https://poc.biu.life/ti/QR3a1dFNwjsNThxqZFG32-z9k8Ff2g9Cxa4lHxX6EGxzVNbPPkl7g5RvT1WyuMJoV7khQr74069bEdsRWPb_lg
references:
- https://github.com/jhonnybonny/nuclei-templates-bitrix/blob/main/bitrix24-installer.yaml
- https://github.com/jhonnybonny/bitrix-nuclei-templates
- https://www.scribd.com/document/750003702/nykaa
- https://github.com/emadshanab/nuclei-bitrix-templates
---

# bitrix24-installer: Bitrix24 Installation Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/QR3a1dFNwjsNThxqZFG32-z9k8Ff2g9Cxa4lHxX6EGxzVNbPPkl7g5RvT1WyuMJoV7khQr74069bEdsRWPb_lg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：bitrix24
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Bitrix24 is susceptible to the Installation page exposure due to misconfiguration.

## PoC

```yaml
id: bitrix24-installer

info:
  name: Bitrix24 Installation Exposure
  author: DhiyaneshDK
  severity: high
  description: Bitrix24 is susceptible to the Installation page exposure due to misconfiguration.
  classification:
    cpe: cpe:2.3:a:bitrix24:bitrix24:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: bitrix24
    product: bitrix24
    shodan-query: http.favicon.hash:-2115208104
  tags: misconfig,bitrix24,install,exposure,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - 'Start installation'
          - 'Bitrix24'
        condition: and

      - type: word
        part: header
        words:
          - "text/html"

      - type: status
        status:
          - 200
# digest: 490a0046304402203750717c5b0812ca37aceae673cd94c7634eee13a7e66e48e1c6660740ac90380220643bd5fe756456eb390457e3bd734fd51058d0b46e5121a9c659f11d0e7efd28:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_bitrix24-installer-bitrix24-installation-exposure.yaml`](../../pocs/2025/2025_bitrix24-installer-bitrix24-installation-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/bitrix24-installer.yaml
- https://github.com/jhonnybonny/nuclei-templates-bitrix/blob/main/bitrix24-installer.yaml
- https://github.com/jhonnybonny/bitrix-nuclei-templates
- https://www.scribd.com/document/750003702/nykaa
- https://github.com/emadshanab/nuclei-bitrix-templates
