---
title: 'dynamic-container-host: Dynamics Container Host - Detect'
cve: ''
severity: 低危
type: ''
vendor: ''
product: Dynamics Container Host
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/dynamic-container-host.yaml
biupoc_url: https://poc.biu.life/ti/ZoFz3IEd74ylALBjMFVwhKcsUFt0OpMUFYT5Yyg1oX_5oAWeVcG_sSHDjXKhqChpQsFW93ca7Q-tmkM9S5PHhb6TqQ0
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/dynamic-container-host.yaml
---

# dynamic-container-host: Dynamics Container Host - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ZoFz3IEd74ylALBjMFVwhKcsUFt0OpMUFYT5Yyg1oX_5oAWeVcG_sSHDjXKhqChpQsFW93ca7Q-tmkM9S5PHhb6TqQ0) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Dynamics Container Host
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Dynamics Container Host is detected in this template.

## PoC

```yaml
id: dynamic-container-host

info:
  name: Dynamics Container Host - Detect
  author: DhiyaneshDk
  severity: low
  description: Dynamics Container Host is detected in this template.
  reference:
    - https://www.facebook.com/photo/?fbid=631801132323743&set=pcb.631801782323678
  metadata:
    verified: true
    max-request: 1
    shodan-query: title:"Dynamics Container Host"
  tags: exposure,dynamic,container,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - '<title>Dynamics Container Host</title>'

      - type: status
        status:
          - 200
# digest: 4b0a00483046022100e045f48016ac88099b142d1508d07bb6de3fd79f007f71c9a77378b0c1520ffd022100a21bdd227285e2ea94057c8a9a4b0496141df78b1a6e7178a1e60be06a92a892:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_dynamic-container-host-dynamics-container-host-detect.yaml`](../../pocs/2025/2025_dynamic-container-host-dynamics-container-host-detect.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/dynamic-container-host.yaml
