---
title: 'unauthenticated-prtg: PRTG Traffic Grapher - Unauthenticated Access'
cve: ''
severity: 高危
type: ''
vendor: ''
product: PRTG Traffic Grapher
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/unauthenticated-prtg.yaml
biupoc_url: https://poc.biu.life/ti/XenyiAV4NwoaaN5HQIS2A7t_0AajZ0vnmr31SDSww0OT17gx48yj11ipj0EI26LA5XdRnSr0Kja6Baj34fRt3fzI_9Jzz9KZD41gG1wJfA
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/unauthenticated-prtg.yaml
- https://x.com/DhiyaneshDK/status/1360611227899109376
- https://github.com/DhiyaneshGeek
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v8.0.8
---

# unauthenticated-prtg: PRTG Traffic Grapher - Unauthenticated Access

> 数据来源：[BiuPoC](https://poc.biu.life/ti/XenyiAV4NwoaaN5HQIS2A7t_0AajZ0vnmr31SDSww0OT17gx48yj11ipj0EI26LA5XdRnSr0Kja6Baj34fRt3fzI_9Jzz9KZD41gG1wJfA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：PRTG Traffic Grapher
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

PRTG Traffic Grapher was able to be accessed with no authentication requirements in place.

## PoC

```yaml
id: unauthenticated-prtg

info:
  name: PRTG Traffic Grapher - Unauthenticated Access
  author: dhiyaneshDK
  severity: high
  description: PRTG Traffic Grapher was able to be accessed with no authentication requirements in place.
  reference:
    - https://www.exploit-db.com/ghdb/5808
  metadata:
    max-request: 1
  tags: config,unauth,prtg,edb,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/sensorlist.htm"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - 'PRTG Traffic Grapher'
        condition: and

      - type: status
        status:
          - 200
# digest: 4a0a004730450220464a9c8ffd95fb871cffb63759c7970b75a885bebacdce1892fd9d914134ad50022100dbad8dc0e1de5115d3e0e4d0444db15aa3f609803b88eab4b072cde3cb5e9316:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_unauthenticated-prtg-prtg-traffic-grapher-unauthenticated-access.yaml`](../../pocs/2025/2025_unauthenticated-prtg-prtg-traffic-grapher-unauthenticated-access.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/unauthenticated-prtg.yaml
- https://x.com/DhiyaneshDK/status/1360611227899109376
- https://github.com/DhiyaneshGeek
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v8.0.8
