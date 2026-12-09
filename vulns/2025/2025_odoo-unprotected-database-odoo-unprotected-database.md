---
title: 'odoo-unprotected-database: Odoo - Unprotected Database'
cve: ''
severity: 高危
type: ''
vendor: odoo
product: Odoo
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/odoo-unprotected-database.yaml
biupoc_url: https://poc.biu.life/ti/DvrLbOQiWxj5rHmd24-Qpxwipvy_MdV0U_XtA-HgClZTOdHcnFN0P5XHD4q9ybC4m1-y8YjSqHHYRuXzvX0f
references:
- https://www.tenable.com/plugins/was/114372
- https://github.com/odoo/odoo/issues/49811
- https://vulners.com/nessus/WEB_APPLICATION_SCANNING_114372
- https://harishchowdary412.medium.com/odoo-local-file-inclusion-misconfiguration-of-database-13d9a025be5f
- https://www.odoo.com/forum/help-1/how-to-protect-the-manager-database-url-132434
- https://www.tenable.com/plugins/was/114371
- https://ccb.belgium.be/advisories/warning-critical-unauthenticated-database-manager-exposure-odoo-nixos-patch-immediately
- https://s4e.io/tools/odoo-unauthenticated-access-scanner
- https://www.reddit.com/r/Odoo/comments/m0gihw/how_to_secure_the_database_manager_on_a/
- https://www.invicti.com/web-application-vulnerabilities/unrestricted-access-to-odoo-db-manager
- https://www.youtube.com/watch?v=L0LC4qlmtjA
---

# odoo-unprotected-database: Odoo - Unprotected Database

> 数据来源：[BiuPoC](https://poc.biu.life/ti/DvrLbOQiWxj5rHmd24-Qpxwipvy_MdV0U_XtA-HgClZTOdHcnFN0P5XHD4q9ybC4m1-y8YjSqHHYRuXzvX0f) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Odoo
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

The system has an Odoo application whose database manager is unprotected, indicating potential unauthorized access.

## PoC

```yaml
id: odoo-unprotected-database

info:
  name: Odoo - Unprotected Database
  author: pdteam
  severity: critical
  description: |
    The system has an Odoo application whose database manager is unprotected, indicating potential unauthorized access.
  remediation: |
    Implement and enforce proper authentication and access control measures to protect the Odoo database manager.
  classification:
    cpe: cpe:2.3:a:odoo:odoo:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: odoo
    product: odoo
    shodan-query: title:"Odoo"
  tags: odoo,database,unauth,misconfig,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/web/database/manager'

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "Warning, your Odoo database manager is not protected."

      - type: word
        words:
          - "The database manager has been disabled by the administrator"
        negative: true

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100e26b4f1aaf441830e8b7978e5e2d543e6100d1dd39d08592af93cd0f2b16c1c302207872ce231fe5eda99ebb9d393e1b31b515d7b142a780e699a6f0f846492520ae:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_odoo-unprotected-database-odoo-unprotected-database.yaml`](../../pocs/2025/2025_odoo-unprotected-database-odoo-unprotected-database.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/odoo-unprotected-database.yaml
- https://www.tenable.com/plugins/was/114372
- https://github.com/odoo/odoo/issues/49811
- https://vulners.com/nessus/WEB_APPLICATION_SCANNING_114372
- https://harishchowdary412.medium.com/odoo-local-file-inclusion-misconfiguration-of-database-13d9a025be5f
- https://www.odoo.com/forum/help-1/how-to-protect-the-manager-database-url-132434
- https://www.tenable.com/plugins/was/114371
- https://ccb.belgium.be/advisories/warning-critical-unauthenticated-database-manager-exposure-odoo-nixos-patch-immediately
- https://s4e.io/tools/odoo-unauthenticated-access-scanner
- https://www.reddit.com/r/Odoo/comments/m0gihw/how_to_secure_the_database_manager_on_a/
- https://www.invicti.com/web-application-vulnerabilities/unrestricted-access-to-odoo-db-manager
- https://www.youtube.com/watch?v=L0LC4qlmtjA
