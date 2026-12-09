---
title: 'unigui-server-monitor-exposure: UniGUI Server Monitor Panel - Exposure'
cve: ''
severity: 低危
type: ''
vendor: ''
product: UniGUI Server Monitor Panel
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/unigui-server-monitor-exposure.yaml
biupoc_url: https://poc.biu.life/ti/x9EfOP2NVvD4abdstoRNOTptYJUHZpCsrGIlFN7zq8fJqI2xtw8sud0m2q5nTInKOVRziBi-dX1A1cXbFEbZ7hc6hUjMeCX0yA19Wv1sC2XC
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/unigui-server-monitor-exposure.yaml
- https://s4e.io/tools/unigui-server-monitor-panel-exposure-scanner
- https://unigui.com/doc/online_help/using-server-monitor-(server-c.htm
- https://forums.unigui.com/index.php?/topic/42241-server-monitor-server-control-panel-api/
- https://www.unigui.com/doc/online_help/monitoring-sessions.htm
---

# unigui-server-monitor-exposure: UniGUI Server Monitor Panel - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/x9EfOP2NVvD4abdstoRNOTptYJUHZpCsrGIlFN7zq8fJqI2xtw8sud0m2q5nTInKOVRziBi-dX1A1cXbFEbZ7hc6hUjMeCX0yA19Wv1sC2XC) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：UniGUI Server Monitor Panel
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Detects exposed UniGUI Server Monitor Panels which could reveal sensitive server statistics, users sessions, licensing information and others data.

## PoC

```yaml
id: unigui-server-monitor-exposure

info:
  name: UniGUI Server Monitor Panel - Exposure
  author: serrapa
  severity: low
  description: |
    Detects exposed UniGUI Server Monitor Panels which could reveal sensitive server statistics, users sessions, licensing information and others data.
  reference:
    - https://www.unigui.com/doc/online_help/using-server-monitor-(server-c.htm
  metadata:
    verified: true
    max-request: 1
    shodan-query: title:"uniGUI"
    fofa-query: title="uniGUI"
  tags: exposure,unigui,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/server"

    matchers-condition: and
    matchers:
      - type: dsl
        dsl:
          - 'contains_any(body, "uniGUI Standalone Server", "uniGUI License Information", "Server Statistics")'
          - 'status_code == 200'
        condition: and

      - type: dsl
        dsl:
          - 'contains(body, "layout:\"fit\",title:\"uniGUI Standalone Server\"")'
          - 'contains(body, "layout:\"absolute\",title:\"Server Statistics\"")'
        condition: or
# digest: 4a0a00473045022021f4ace1f839cc1b5367a7bad81d4dbfb3138a10b026b0de142d43ca92c4e5af022100a6c946574c1786c82167f9556928093de7fafb4b4e6dc72601c4c3583bdfe770:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_unigui-server-monitor-exposure-unigui-server-monitor-panel-exposure.yaml`](../../pocs/2025/2025_unigui-server-monitor-exposure-unigui-server-monitor-panel-exposure.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/unigui-server-monitor-exposure.yaml
- https://s4e.io/tools/unigui-server-monitor-panel-exposure-scanner
- https://unigui.com/doc/online_help/using-server-monitor-(server-c.htm
- https://forums.unigui.com/index.php?/topic/42241-server-monitor-server-control-panel-api/
- https://www.unigui.com/doc/online_help/monitoring-sessions.htm
