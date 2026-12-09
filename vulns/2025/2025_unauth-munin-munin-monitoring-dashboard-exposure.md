---
title: 'unauth-munin: Munin Monitoring Dashboard - Exposure'
cve: ''
severity: 中危
type: ''
vendor: ''
product: Munin Monitoring Dashboard
published: '2025-12-12'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/unauth-munin.yaml
biupoc_url: https://poc.biu.life/ti/T1B5ZeBC3MTWUFC_GUCfV841tPNDiaRglGzb2gwbOtwQmEwwyYBztznAsGibL0zUjXJ0hMDlg8x5I49RgYEW3zGNcK4uqxKl
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/unauth-munin.yaml
- https://pentest-tools.com/vulnerabilities-exploits/munin-monitoring-dashboard-exposure_28263
- https://s4e.io/tools/munin-monitoring-dashboard-exposure-detection-scanner
- https://github.com/projectdiscovery/nuclei-templates/releases
- https://munin-monitoring.org/
---

# unauth-munin: Munin Monitoring Dashboard - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/T1B5ZeBC3MTWUFC_GUCfV841tPNDiaRglGzb2gwbOtwQmEwwyYBztznAsGibL0zUjXJ0hMDlg8x5I49RgYEW3zGNcK4uqxKl) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Munin Monitoring Dashboard
- **收录日期**：2025-12-12
- **PoC 状态**：Public

## 描述

Detected Munin monitoring dashboard, exposing system metrics and server statistics.

## PoC

```yaml
id: unauth-munin

info:
  name: Munin Monitoring Dashboard - Exposure
  author: 0x_Akoko
  severity: medium
  description: |
    Detected Munin monitoring dashboard, exposing system metrics and server statistics.
  reference:
    - https://munin-monitoring.org/
  metadata:
    verified: true
    max-request: 2
    shodan-query: http.title:"Munin"
    fofa-query: title="Munin"
  tags: exposure,munin,monitoring,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"
      - "{{BaseURL}}/munin/"

    stop-at-first-match: true

    matchers:
      - type: dsl
        dsl:
          - 'status_code == 200'
          - 'regex("(?i)<title>[^<]*munin[^<]*</title>", body)'
          - 'contains_all(body, "Munin", "Overview", "munin-monitoring")'
        condition: and
# digest: 4a0a0047304502210086a501ab3bb9d00ab9ce6da0a63f4e2823c375e137a0e8b3b3f20da746af99ff02206ab73e0e01ea23f1ab4283db17b7944a97bdd53526a7142bb3318c0e08ffe281:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_unauth-munin-munin-monitoring-dashboard-exposure.yaml`](../../pocs/2025/2025_unauth-munin-munin-monitoring-dashboard-exposure.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/unauth-munin.yaml
- https://pentest-tools.com/vulnerabilities-exploits/munin-monitoring-dashboard-exposure_28263
- https://s4e.io/tools/munin-monitoring-dashboard-exposure-detection-scanner
- https://github.com/projectdiscovery/nuclei-templates/releases
- https://munin-monitoring.org/
