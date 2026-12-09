---
title: 'invoice-ninja-installer: Invoice Ninja Setup Page - Exposure'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Invoice Ninja
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/invoice-ninja-installer.yaml
biupoc_url: https://poc.biu.life/ti/c_h_zW9qn52iuhqbccH7fy4csSj6Z3Re1_t2ZuwiYaXItBRH9GMirVLdamsoIFU_jd9BaNhxBY_gHt4xu-e4nBYycMQJZNN-yHu5vCk
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.8.8
- https://s4e.io/tools/invoice-ninja-installation-page-exposure-scanner
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/invoice-ninja-installer.yaml
- https://forum.invoiceninja.com/t/how-to-install-manually-invoice-ninja-v5/14615
- https://invoiceninja.github.io/docs/self-host/self-host-installation
- https://invoiceninja.com/installers/
- https://www.invoiceninja.org/
---

# invoice-ninja-installer: Invoice Ninja Setup Page - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/c_h_zW9qn52iuhqbccH7fy4csSj6Z3Re1_t2ZuwiYaXItBRH9GMirVLdamsoIFU_jd9BaNhxBY_gHt4xu-e4nBYycMQJZNN-yHu5vCk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Invoice Ninja
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Detects exposed Invoice Ninja Setup page.

## PoC

```yaml
id: invoice-ninja-installer

info:
  name: Invoice Ninja Setup Page - Exposure
  author: DhiyaneshDK
  severity: high
  description: |
    Detects exposed Invoice Ninja Setup page.
  reference:
    - https://invoiceninja.com/
  metadata:
    verified: true
    max-request: 1
    shodan-query: html:"Invoice Ninja Setup"
  tags: misconfig,install,exposure,invoice,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/setup"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "Invoice Ninja Setup"

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100d27d2ffe9831077db0dccd0c34dcf8509d0d5dff77ed0798ffee2aa63d8f4c4b0220486d5cd160b753f4e69552a15fe53a838c8f1b5bd53eef9ae224ee23e13722bb:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_invoice-ninja-installer-invoice-ninja-setup-page-exposure.yaml`](../../pocs/2025/2025_invoice-ninja-installer-invoice-ninja-setup-page-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/invoice-ninja-installer.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.8.8
- https://s4e.io/tools/invoice-ninja-installation-page-exposure-scanner
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/invoice-ninja-installer.yaml
- https://forum.invoiceninja.com/t/how-to-install-manually-invoice-ninja-v5/14615
- https://invoiceninja.github.io/docs/self-host/self-host-installation
- https://invoiceninja.com/installers/
- https://www.invoiceninja.org/
