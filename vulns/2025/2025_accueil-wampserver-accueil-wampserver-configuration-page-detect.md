---
title: 'accueil-wampserver: Accueil WAMPSERVER Configuration Page - Detect'
cve: ''
severity: 中危
type: ''
vendor: wampserver
product: WampServer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/accueil-wampserver.yaml
biupoc_url: https://poc.biu.life/ti/Fif6GQdlfE_B8V_zX-kkVsAIEXWF2MrLGgNhwB8cDqewExxdP9EVs91OmVvIDxHgo1cc7Y-OmDMeAupnw0IciXjkIyvXybWlQCUxOp-bhBDv9YKgo-Q
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/accueil-wampserver.yaml
- https://s4e.io/tools/accueil-wampserver-exposure-scanner
- http://201.99.44.50/?lang=fr
- http://137.74.40.60/
- http://45.115.86.120/?lang=fr
- https://espace.fidelium.ma/
- http://www.e-d.fr/
- https://student-accomodation.unige.ch/
- http://125.73.143.163:8080/?lang=fr
---

# accueil-wampserver: Accueil WAMPSERVER Configuration Page - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Fif6GQdlfE_B8V_zX-kkVsAIEXWF2MrLGgNhwB8cDqewExxdP9EVs91OmVvIDxHgo1cc7Y-OmDMeAupnw0IciXjkIyvXybWlQCUxOp-bhBDv9YKgo-Q) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：WampServer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Accueil WAMPSERVER configuration page was detected.

## PoC

```yaml
id: accueil-wampserver

info:
  name: Accueil WAMPSERVER Configuration Page - Detect
  author: tess
  severity: medium
  description: Accueil WAMPSERVER configuration page was detected.
  remediation: Restrict access to the WAMP server configuration page and sub-tools.
  reference:
    - https://www.wampserver.com/
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N
    cvss-score: 5.3
    cwe-id: CWE-200
    cpe: cpe:2.3:a:wampserver:wampserver:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    shodan-query: http.title:"Accueil WAMPSERVER"
    product: wampserver
    vendor: wampserver
  tags: exposure,accueil,wampserver,config,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "Accueil WAMPSERVER"
          - "Configuration Serveur"
        condition: and

      - type: status
        status:
          - 200
# digest: 4a0a00473045022023429ce28d613954762f91ba2458055749ae24b1fa29087c264a6ffbf457bb97022100a2d1d3c5f3ce9a1625de58fcfa886ecb30d213b5abca0b5e707c87e6d07ee321:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_accueil-wampserver-accueil-wampserver-configuration-page-detect.yaml`](../../pocs/2025/2025_accueil-wampserver-accueil-wampserver-configuration-page-detect.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/accueil-wampserver.yaml
- https://s4e.io/tools/accueil-wampserver-exposure-scanner
- http://201.99.44.50/?lang=fr
- http://137.74.40.60/
- http://45.115.86.120/?lang=fr
- https://espace.fidelium.ma/
- http://www.e-d.fr/
- https://student-accomodation.unige.ch/
- http://125.73.143.163:8080/?lang=fr
