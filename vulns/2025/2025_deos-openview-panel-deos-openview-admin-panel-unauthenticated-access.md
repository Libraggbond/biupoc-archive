---
title: 'deos-openview-panel: DEOS OPENview Admin Panel Unauthenticated Access'
cve: ''
severity: 高危
type: ''
vendor: ''
product: deos-openview-panel
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/deos-openview-admin.yaml
biupoc_url: https://poc.biu.life/ti/jMmiZEnEkxCNGXesPvIjhW8vx0MNXMmxTt0FUv-GJgQX08cGNJSPb9Ph5vRfwV4ha9flxIWIOKrIILsWTklS2-DvbaJ7vhy7G1P5UGq8I5W43jevbsQ9pA
references:
- https://s4e.io/tools/deos-openview-admin-panel-unauthenticated-access-scanner
- https://s4e.io/tools/deos-open-500ems-controller-admin-exposure-vulnerability-detection-scanner
---

# deos-openview-panel: DEOS OPENview Admin Panel Unauthenticated Access

> 数据来源：[BiuPoC](https://poc.biu.life/ti/jMmiZEnEkxCNGXesPvIjhW8vx0MNXMmxTt0FUv-GJgQX08cGNJSPb9Ph5vRfwV4ha9flxIWIOKrIILsWTklS2-DvbaJ7vhy7G1P5UGq8I5W43jevbsQ9pA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：deos-openview-panel
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

The DEOS OPENview administrative panel is accessible without authentication.

## PoC

```yaml
id: deos-openview-panel

info:
  name: DEOS OPENview Admin Panel Unauthenticated Access
  author: sullo
  severity: high
  description: The DEOS OPENview administrative panel is accessible without authentication.
  reference:
    - https://www.deos-ag.com/
  classification:
    cvss-metrics: CVSS:3.0/AV:N/AC:L/PR:N/UI:N/S:C/C:H/I:N/A:N
    cvss-score: 8.6
    cwe-id: CWE-284
  metadata:
    max-request: 1
  tags: openview,disclosure,panel,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/client/index.html"

    matchers-condition: and
    matchers:
      - type: status
        status:
          - 200

      - type: word
        part: body
        words:
          - '<title>OPENview</title>'
# digest: 4b0a00483046022100d83af0d15d680b14ab62853e1d2e01e122b323f0e08f2d83f9c8db87fb884295022100c8e388282d38327d490e7e9d3f6d573c9da3b32238cfb82b2d606f633f878f64:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_deos-openview-panel-deos-openview-admin-panel-unauthenticated-access.yaml`](../../pocs/2025/2025_deos-openview-panel-deos-openview-admin-panel-unauthenticated-access.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/deos-openview-admin.yaml
- https://s4e.io/tools/deos-openview-admin-panel-unauthenticated-access-scanner
- https://s4e.io/tools/deos-open-500ems-controller-admin-exposure-vulnerability-detection-scanner
