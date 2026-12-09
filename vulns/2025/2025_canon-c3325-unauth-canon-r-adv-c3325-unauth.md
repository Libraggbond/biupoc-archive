---
title: 'canon-c3325-unauth: Canon R-ADV C3325 - Unauth'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Canon R-ADV C3325
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/canon-c3325-unauth.yaml
biupoc_url: https://poc.biu.life/ti/OXoN5wlcIZZKlqB4L5TAWVDdWBgSBjQPOb-hpr2oSiIMN8x57efZdUdiOh52xRNfAa59OJIrVEROFniVpSE
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.1
- https://s4e.io/tools/canon-r-adv-c3325-unauth-dashboard-scanner
- https://github.com/projectdiscovery/nuclei-templates
- https://github.com/projectdiscovery/nuclei-templates/issues/15955
---

# canon-c3325-unauth: Canon R-ADV C3325 - Unauth

> 数据来源：[BiuPoC](https://poc.biu.life/ti/OXoN5wlcIZZKlqB4L5TAWVDdWBgSBjQPOb-hpr2oSiIMN8x57efZdUdiOh52xRNfAa59OJIrVEROFniVpSE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Canon R-ADV C3325
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Canon R-ADV C3325 unauthenticated dashboard has been exposed.

## PoC

```yaml
id: canon-c3325-unauth

info:
  name: Canon R-ADV C3325 - Unauth
  author: ritikchaddha
  severity: high
  description: |
    Canon R-ADV C3325 unauthenticated dashboard has been exposed.
  metadata:
    verified: true
    max-request: 1
    shodan-query: title:"c3325"
  tags: canon,c3325,unauth,exposure,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "writeln('Log Out"
          - "Remote UI : Portal"
        condition: and

      - type: status
        status:
          - 200
# digest: 490a0046304402200d03d43554f0b24c1d7cb71f42474e7f0dc110db31c1826f5b2d277be8795a75022079363bb1b41b2d71d4da8033443ac067fad9a195927a45102022edf545dc565b:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_canon-c3325-unauth-canon-r-adv-c3325-unauth.yaml`](../../pocs/2025/2025_canon-c3325-unauth-canon-r-adv-c3325-unauth.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/canon-c3325-unauth.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.1
- https://s4e.io/tools/canon-r-adv-c3325-unauth-dashboard-scanner
- https://github.com/projectdiscovery/nuclei-templates
- https://github.com/projectdiscovery/nuclei-templates/issues/15955
