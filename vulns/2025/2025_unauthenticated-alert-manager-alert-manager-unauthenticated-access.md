---
title: 'unauthenticated-alert-manager: Alert Manager - Unauthenticated Access'
cve: ''
severity: 高危
type: ''
vendor: prometheus
product: Alert Manager
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/unauthenticated-alert-manager.yaml
biupoc_url: https://poc.biu.life/ti/RjutLBNi75-6Z-7EzM-JukF0bt4ewmmmVkB1XUIxRwon0jVB1jd-9bFBM_-UwwB_EzBm4t7hsPnKzxbM7V5Of-f_0vA_SrPObOM
references:
- https://s4e.io/tools/alert-manager-unauthenticated-access-scanner
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v8.4.1
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfigurations/unauthenticated-alert-manager.yaml
- https://www.scribd.com/document/750003702/nykaa
- https://www.ddosi.org/one-fox-v5/
---

# unauthenticated-alert-manager: Alert Manager - Unauthenticated Access

> 数据来源：[BiuPoC](https://poc.biu.life/ti/RjutLBNi75-6Z-7EzM-JukF0bt4ewmmmVkB1XUIxRwon0jVB1jd-9bFBM_-UwwB_EzBm4t7hsPnKzxbM7V5Of-f_0vA_SrPObOM) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Alert Manager
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Alert Manager was able to be accessed with no authentication requirements in place.

## PoC

```yaml
id: unauthenticated-alert-manager

info:
  name: Alert Manager - Unauthenticated Access
  author: dhiyaneshDK
  severity: high
  description: Alert Manager was able to be accessed with no authentication requirements in place.
  classification:
    cpe: cpe:2.3:a:prometheus:alertmanager:*:*:*:*:*:*:*:*
  metadata:
    max-request: 1
    vendor: prometheus
    product: alertmanager
    shodan-query: http.title:"Alertmanager"
  tags: unauth,alertmanager,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/#/alerts"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - '<title>Alertmanager</title>'

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100ff3ba58928002e834484b0f0ea03f47e25c4727d4db31fad427387c8eed2f2d102201d705b164acb06406e2197c91147f952bfc4f0dda67957aca2d67f371a22e496:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_unauthenticated-alert-manager-alert-manager-unauthenticated-access.yaml`](../../pocs/2025/2025_unauthenticated-alert-manager-alert-manager-unauthenticated-access.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/unauthenticated-alert-manager.yaml
- https://s4e.io/tools/alert-manager-unauthenticated-access-scanner
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v8.4.1
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfigurations/unauthenticated-alert-manager.yaml
- https://www.scribd.com/document/750003702/nykaa
- https://www.ddosi.org/one-fox-v5/
