---
title: 'beego-admin-dashboard: Beego Admin Dashboard Panel- Detect'
cve: ''
severity: 中危
type: ''
vendor: beego
product: beego-admin-dashboard
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposed-panels/beego-admin-dashboard.yaml
biupoc_url: https://poc.biu.life/ti/eBiLhnzRkjec-pI7HGc9R7yrwgUnPBFpams6Q0amL2riKyJTI1dWarUJ765uDj35UrJsH2QgiLgtvwKcKCRzlwObZBradTA
references:
- https://s4e.io/tools/beego-panel-detection-scanner
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/exposed-panels/beego-admin-dashboard.yaml
- https://github.com/beego/admin
- https://beegodoc.com/en-US/developing/web/admin/
- https://github.com/jun283/beegoAdmin
- https://sourcegraph.com/github.com/beego/admin
- https://pkg.go.dev/github.com/beego/beego/v2/core/admin
---

# beego-admin-dashboard: Beego Admin Dashboard Panel- Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/eBiLhnzRkjec-pI7HGc9R7yrwgUnPBFpams6Q0amL2riKyJTI1dWarUJ765uDj35UrJsH2QgiLgtvwKcKCRzlwObZBradTA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：beego-admin-dashboard
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Beego Admin Dashboard panel was detected.

## PoC

```yaml
id: beego-admin-dashboard

info:
  name: Beego Admin Dashboard Panel- Detect
  author: DhiyaneshDk
  severity: medium
  description: Beego Admin Dashboard panel was detected.
  reference:
    - https://github.com/beego
    - https://twitter.com/shaybt12/status/1584112903577567234/photo/1
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N
    cvss-score: 5.3
    cwe-id: CWE-200
    cpe: cpe:2.3:a:beego:beego:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: beego
    product: beego
    shodan-query:
      - html:"Beego Admin Dashboard"
      - http.html:"beego admin dashboard"
    fofa-query: body="beego admin dashboard"
  tags: panel,beego,unauth,discovery

http:
  - method: GET
    path:
      - '{{BaseURL}}/listconf?command=conf'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - 'Welcome to Beego Admin Dashboard'
          - 'Configurations'
        condition: and

      - type: word
        part: header
        words:
          - "text/html"

      - type: status
        status:
          - 200
# digest: 490a00463044022053960ae54bd33a33453e9b9d4fbced83cee5ccc2caf20c85227f4fa0cad1e920022050ca2eb0ca2ea9b87a2c60ab80e56cd5c98a444485ba3cbdf626bec852919ba1:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_beego-admin-dashboard-beego-admin-dashboard-panel-detect.yaml`](../../pocs/2025/2025_beego-admin-dashboard-beego-admin-dashboard-panel-detect.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposed-panels/beego-admin-dashboard.yaml
- https://s4e.io/tools/beego-panel-detection-scanner
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/exposed-panels/beego-admin-dashboard.yaml
- https://github.com/beego/admin
- https://beegodoc.com/en-US/developing/web/admin/
- https://github.com/jun283/beegoAdmin
- https://sourcegraph.com/github.com/beego/admin
- https://pkg.go.dev/github.com/beego/beego/v2/core/admin
