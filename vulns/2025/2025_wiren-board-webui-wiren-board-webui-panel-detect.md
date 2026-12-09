---
title: 'wiren-board-webui: Wiren Board WebUI Panel - Detect'
cve: ''
severity: 中危
type: ''
vendor: ''
product: Wiren Board WebUI
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposed-panels/wiren-board-webui.yaml
biupoc_url: https://poc.biu.life/ti/V68lVarb-aHVNMYfvBBXuNmeE_B-mwgOvHVGqWcldB3AfVr3tQrtfOe1_66bPfo2GQr6qgsNknMF-aJ51rObUH35434TDA
references:
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/exposed-panels/wiren-board-webui.yaml
---

# wiren-board-webui: Wiren Board WebUI Panel - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/V68lVarb-aHVNMYfvBBXuNmeE_B-mwgOvHVGqWcldB3AfVr3tQrtfOe1_66bPfo2GQr6qgsNknMF-aJ51rObUH35434TDA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Wiren Board WebUI
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Wiren Board WebUI panel was detected.

## PoC

```yaml
id: wiren-board-webui

info:
  name: Wiren Board WebUI Panel - Detect
  author: tess
  severity: medium
  description: Wiren Board WebUI panel was detected.
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:L/A:N
    cvss-score: 6.5
    cwe-id: CWE-200
  metadata:
    verified: true
    max-request: 1
    shodan-query: http.title:"Wiren Board Web UI"
  tags: panel,exposure,wiren,discovery

http:
  - method: GET
    path:
      - '{{BaseURL}}/#!/dashboards'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "Wiren Board Web UI"
          - "accessLevel"
        condition: and

      - type: word
        part: header
        words:
          - text/html

      - type: status
        status:
          - 200
# digest: 4a0a004730450220154dd2794bfb9dbfb82e9b231a88c64bb1813370fbe9185370c58bcd94ce3d96022100a35427247a24bbae04bae44436617494f96e7cedfff61c81e7e5a77497070b5c:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_wiren-board-webui-wiren-board-webui-panel-detect.yaml`](../../pocs/2025/2025_wiren-board-webui-wiren-board-webui-panel-detect.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposed-panels/wiren-board-webui.yaml
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/exposed-panels/wiren-board-webui.yaml
