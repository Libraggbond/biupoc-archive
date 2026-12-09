---
title: 'opache-control-panel: Opache control Panel - Unauthenticated Access'
cve: ''
severity: 中危
type: ''
vendor: ''
product: Opache control panel
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/unauth-opache-control-panel.yaml
biupoc_url: https://poc.biu.life/ti/3J1gEW2gGnbCsyaggufFGQKUpnbQpWXQon6LLAyrRbZ7LsAkSO9d9Uapvxu5PtQ3XTb0dBboxyCornPq7lzoO6XiXVNEnkVaR202tLZp2Iw
references:
- https://s4e.io/tools/opache-control-panel-unauthenticated-access-scanner
- https://github.com/SleepingBag945/dddd/releases
- https://github.com/SleepingBag945/dddd/blob/main/Update.md
- https://www.scribd.com/document/750003702/nykaa
---

# opache-control-panel: Opache control Panel - Unauthenticated Access

> 数据来源：[BiuPoC](https://poc.biu.life/ti/3J1gEW2gGnbCsyaggufFGQKUpnbQpWXQon6LLAyrRbZ7LsAkSO9d9Uapvxu5PtQ3XTb0dBboxyCornPq7lzoO6XiXVNEnkVaR202tLZp2Iw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Opache control panel
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Opache control Panel is exposed.

## PoC

```yaml
id: opache-control-panel

info:
  name: Opache control Panel - Unauthenticated Access
  author: pussycat0x
  severity: medium
  description: Opache control Panel is exposed.
  metadata:
    verified: true
    max-request: 2
    shodan-query: http.title:"Opcache Control Panel"
  tags: misconfig,opache,exposure,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"
      - "{{BaseURL}}/ocp.php"

    stop-at-first-match: true
    matchers:
      - type: dsl
        dsl:
          - 'status_code == 200'
          - 'contains_all(body, "Opcache Control Panel", "Reset", "Files")'
        condition: and
# digest: 4b0a0048304602210097003417265e9153a507d3f27a2019ef1930fae0a5785957b98ac9894f0657ff022100b859802c9187f3638b82f0c620577714b2ff4bfb2bbed5676bc68838155e87f5:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_opache-control-panel-opache-control-panel-unauthenticated-access.yaml`](../../pocs/2025/2025_opache-control-panel-opache-control-panel-unauthenticated-access.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/unauth-opache-control-panel.yaml
- https://s4e.io/tools/opache-control-panel-unauthenticated-access-scanner
- https://github.com/SleepingBag945/dddd/releases
- https://github.com/SleepingBag945/dddd/blob/main/Update.md
- https://www.scribd.com/document/750003702/nykaa
