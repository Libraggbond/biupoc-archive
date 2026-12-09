---
title: 'administrate-dashboard: Administrate Dashboard Exposure'
cve: ''
severity: 高危
type: ''
vendor: ''
product: administatedashboard
published: '2026-01-24'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/administrate-dashboard.yaml
biupoc_url: https://poc.biu.life/ti/KaO5xMlztZI6GVbEleHRiK92qG9dKg0G-FBaZBYa5YNCBg_iNTMLggaZ6jaaZ6z-BvwL6po-NC8DLOYvqE8e3A
references:
- https://pentest-tools.com/vulnerabilities-exploits/administrate-dashboard-exposure_28641
- https://s4e.io/tools/administrate-dashboard-exposure-8714
- https://github.com/projectdiscovery/nuclei-templates
- https://cve.imfht.com/poc_detail/b74fccc8df5833272294b0aacdfcda453ea0d6ed
---

# administrate-dashboard: Administrate Dashboard Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/KaO5xMlztZI6GVbEleHRiK92qG9dKg0G-FBaZBYa5YNCBg_iNTMLggaZ6jaaZ6z-BvwL6po-NC8DLOYvqE8e3A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：administatedashboard
- **收录日期**：2026-01-24
- **PoC 状态**：Public

## 描述

Administrate Dashboard was exposed.

## PoC

```yaml
id: administrate-dashboard

info:
  name: Administrate Dashboard Exposure
  author: DhiyaneshDk
  severity: high
  description: |
    Administrate Dashboard was exposed.
  reference:
    - https://github.com/thoughtbot/administrate
  metadata:
    verified: true
    max-request: 1
    fofa-query: body="Administrate"
  tags: exposure,administrate,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/admin"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - 'Search Customers'
          - 'Administrate'
          - 'New customer</a>'
        condition: and

      - type: status
        status:
          - 200
# digest: 4a0a00473045022022eb557407589833bf924a687deba928b03704df2b695ef598456abbab715b5102210087983a2da52c41cd1a812995293bfd6a07d0c632c8945f69f112a0b9f2c128f1:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_administrate-dashboard-administrate-dashboard-exposure.yaml`](../../pocs/2026/2026_administrate-dashboard-administrate-dashboard-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/administrate-dashboard.yaml
- https://pentest-tools.com/vulnerabilities-exploits/administrate-dashboard-exposure_28641
- https://s4e.io/tools/administrate-dashboard-exposure-8714
- https://github.com/projectdiscovery/nuclei-templates
- https://cve.imfht.com/poc_detail/b74fccc8df5833272294b0aacdfcda453ea0d6ed
