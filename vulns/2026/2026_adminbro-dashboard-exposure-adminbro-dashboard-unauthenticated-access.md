---
title: 'adminbro-dashboard-exposure: AdminBro Dashboard - Unauthenticated Access'
cve: ''
severity: 高危
type: ''
vendor: ''
product: AdminBro Dashboard
published: '2026-01-24'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/adminbro-dashboard-exposure.yaml
biupoc_url: https://poc.biu.life/ti/OBBRjK9ajt5eG2xCjO5pvLAmHABe-6SzjzZ7nH2GPfE9CrQ7qJVBegWIrojby4OfWkwHtWx2Mx19ZIRS-jS5wx3R9E8y6DOWCH-UsltTjsAB7k7dvR7E
references:
- https://pentest-tools.com/vulnerabilities-exploits/adminbro-dashboard-unauthenticated-access_28702
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.8
- https://github.com/projectdiscovery/nuclei-templates
- https://cve.imfht.com/poc_detail/af40bb5f9612597fca7f02b16309426c6910dd9d
---

# adminbro-dashboard-exposure: AdminBro Dashboard - Unauthenticated Access

> 数据来源：[BiuPoC](https://poc.biu.life/ti/OBBRjK9ajt5eG2xCjO5pvLAmHABe-6SzjzZ7nH2GPfE9CrQ7qJVBegWIrojby4OfWkwHtWx2Mx19ZIRS-jS5wx3R9E8y6DOWCH-UsltTjsAB7k7dvR7E) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：AdminBro Dashboard
- **收录日期**：2026-01-24
- **PoC 状态**：Public

## 描述

Detected AdminBro/AdminJS admin panel was exposed without authentication, allowing unauthenticated users to access the admin dashboard and potentially view, modify, or delete sensitive data. This misconfiguration occurred when developers used buildRouter() instead of buildAuthenticatedRouter().

## PoC

```yaml
id: adminbro-dashboard-exposure

info:
  name: AdminBro Dashboard - Unauthenticated Access
  author: 0x_Akoko
  severity: high
  description: |
    Detected AdminBro/AdminJS admin panel was exposed without authentication, allowing unauthenticated users to access the admin dashboard and potentially view, modify, or delete sensitive data. This misconfiguration occurred when developers used buildRouter() instead of buildAuthenticatedRouter().
  reference:
    - https://docs.adminjs.co/basics/authentication
    - https://github.com/SoftwareBrothers/adminjs
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:L/A:N
    cvss-score: 8.2
    cwe-id: CWE-306
  metadata:
    verified: true
    max-request: 2
  tags: adminbro,adminjs,misconfig,exposure,unauth,panel

http:
  - method: GET
    path:
      - "{{BaseURL}}/admin"
      - "{{BaseURL}}/admin/"

    stop-at-first-match: true

    matchers:
      - type: dsl
        dsl:
          - 'status_code == 200'
          - 'contains(content_type, "text/html")'
          - 'contains_all(body, "window.REDUX_STATE", "window.AdminBro", "\"session\":null", "\"resources\":[")'
        condition: and
# digest: 4a0a0047304502207987c58f3615fae17cb9ee480430257046615c9b0120b0e98d104b68ddc63cd7022100e703129d032f4784ec756fe83d6b0e8a4823b04780f67a343290244db33141c5:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_adminbro-dashboard-exposure-adminbro-dashboard-unauthenticated-access.yaml`](../../pocs/2026/2026_adminbro-dashboard-exposure-adminbro-dashboard-unauthenticated-access.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/adminbro-dashboard-exposure.yaml
- https://pentest-tools.com/vulnerabilities-exploits/adminbro-dashboard-unauthenticated-access_28702
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.8
- https://github.com/projectdiscovery/nuclei-templates
- https://cve.imfht.com/poc_detail/af40bb5f9612597fca7f02b16309426c6910dd9d
