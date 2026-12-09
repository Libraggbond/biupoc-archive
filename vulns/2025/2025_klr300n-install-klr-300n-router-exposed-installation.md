---
title: 'klr300n-install: KLR 300N Router - Exposed Installation'
cve: ''
severity: 高危
type: ''
vendor: ''
product: klr300n-install
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/klr300n-installer.yaml
biupoc_url: https://poc.biu.life/ti/xOEPT0liVazRSfseYPvQ3UDU1LmDkrY-F2cijWolWjWPQeuJGRMNq_hEA00llV0jbEHndspnbk08-xiOt_rfFqw3s1GoUPTbFhM
references:
- https://s4e.io/tools/klr-300n-router-installation-page-exposure-scanner
- https://s4e.io/tools/klr-300n-router-panel-detection-scanner
- https://www.manual.sv/keo/klr-300n/manual
- https://www.manual.do/keo/klr-300n/manual
- https://www.manualpdf.com.br/keo/klr-300n/manual
- https://www.youtube.com/watch?v=uodriSHnvkk
---

# klr300n-install: KLR 300N Router - Exposed Installation

> 数据来源：[BiuPoC](https://poc.biu.life/ti/xOEPT0liVazRSfseYPvQ3UDU1LmDkrY-F2cijWolWjWPQeuJGRMNq_hEA00llV0jbEHndspnbk08-xiOt_rfFqw3s1GoUPTbFhM) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：klr300n-install
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Home router wireless KLR 300N setup page were Detected.

## PoC

```yaml
id: klr300n-install

info:
  name: KLR 300N Router - Exposed Installation
  author: andreluna
  severity: high
  description: |
    Home router wireless KLR 300N setup page were Detected.
  reference:
    - http://www.keo.com.br/produtos/roteador-klr-300n
    - http://www.keo.com.br/wp-content/uploads/2017/09/Manual_KLR_300N_03-17_site.pdf
  metadata:
    verified: true
    max-request: 1
    shodan-query: html:"def_wirelesspassword"
  tags: keo,klr300n,misconfig,exposure,iot,install,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    host-redirects: true

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "<title>Roteador Wireless KLR 300N</title>"
          - "def_wirelesspassword"
          - "Installation assitance"
        condition: and

      - type: status
        status:
          - 200
# digest: 4a0a004730450220466dd0ce7d593fec96c83e1c8f4d24c09090bffae59ded3d9a342da65c11eb6b022100891da172fde651e5046554be111b41a172272f3d60a9938ea504caca55a4ad67:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_klr300n-install-klr-300n-router-exposed-installation.yaml`](../../pocs/2025/2025_klr300n-install-klr-300n-router-exposed-installation.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/klr300n-installer.yaml
- https://s4e.io/tools/klr-300n-router-installation-page-exposure-scanner
- https://s4e.io/tools/klr-300n-router-panel-detection-scanner
- https://www.manual.sv/keo/klr-300n/manual
- https://www.manual.do/keo/klr-300n/manual
- https://www.manualpdf.com.br/keo/klr-300n/manual
- https://www.youtube.com/watch?v=uodriSHnvkk
