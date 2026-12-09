---
title: 'syncthing-dashboard: Syncthing Dashboard Exposure'
cve: ''
severity: 中危
type: ''
vendor: syncthing
product: syncthingdashboard
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/syncthing-dashboard.yaml
biupoc_url: https://poc.biu.life/ti/GKg_-us-Gl7fRvQerPkGf4ybjXJtdA99c_Fl9kYXNQLMXZLUQ36zFxnCoSFqSzhxplGPDr4-ZdDX0Vgj
references:
- https://github.com/fdcastel/syncthing-dashboard
- https://www.scribd.com/document/750003702/nykaa
- https://forum.syncthing.net/t/don-t-leave-your-syncthing-open-to-the-world/19777
- https://docs.syncthing.net/users/config.html
- https://github.com/adinhodovic/syncthing-mixin
- https://grafana.com/grafana/dashboards/18203-syncthing/
- https://forum.syncthing.net/t/exposed-bits-security-practices-for-users/24
---

# syncthing-dashboard: Syncthing Dashboard Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/GKg_-us-Gl7fRvQerPkGf4ybjXJtdA99c_Fl9kYXNQLMXZLUQ36zFxnCoSFqSzhxplGPDr4-ZdDX0Vgj) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：syncthingdashboard
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Syncthing Dashboard is exposed.

## PoC

```yaml
id: syncthing-dashboard

info:
  name: Syncthing Dashboard Exposure
  author: fabaff
  severity: medium
  description: Syncthing Dashboard is exposed.
  reference:
    - https://syncthing.net/
  classification:
    cpe: cpe:2.3:a:syncthing:syncthing:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: syncthing
    product: syncthing
    shodan-query: http.html:'ng-app="syncthing"'
  tags: misconfig,syncthing,exposure,discovery

http:
  - method: GET
    path:
      - '{{BaseURL}}'

    host-redirects: true
    max-redirects: 2

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - 'The Syncthing Authors.'
          - 'Actions'
        condition: and

      - type: status
        status:
          - 200
# digest: 4a0a0047304502206bc85759457ca6268788ecd16843107bbf07b35bfc0a583b81eac12d0fce4ee1022100abb80c4b19ab5dadec6a8b199a9abf7813b997f4810b401acf7fdcb6994b6f58:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_syncthing-dashboard-syncthing-dashboard-exposure.yaml`](../../pocs/2025/2025_syncthing-dashboard-syncthing-dashboard-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/syncthing-dashboard.yaml
- https://github.com/fdcastel/syncthing-dashboard
- https://www.scribd.com/document/750003702/nykaa
- https://forum.syncthing.net/t/don-t-leave-your-syncthing-open-to-the-world/19777
- https://docs.syncthing.net/users/config.html
- https://github.com/adinhodovic/syncthing-mixin
- https://grafana.com/grafana/dashboards/18203-syncthing/
- https://forum.syncthing.net/t/exposed-bits-security-practices-for-users/24
