---
title: 'odoo-database-manager: Odoo - Database Manager Discovery'
cve: ''
severity: 低危
type: ''
vendor: odoo
product: odoo-database-manager
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposed-panels/odoo-database-manager.yaml
biupoc_url: https://poc.biu.life/ti/igicrFHgdaWJoqx4AmFkmEYTDUL18rdzC8TIavYoHjPYdJHDHnTNdP6lEzQwTMkK5sPr0m_DatkJCX771N9_fffFGpPE
references:
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/exposed-panels/odoo-database-manager.yaml
- https://www.tenable.com/plugins/was/114371
- https://www.odoo.com/documentation/19.0/administration.html
- https://www.odoo.com/my/databases
- https://www.odoo.com/forum/help-1/odoo-database-manager-120259
- https://www.invicti.com/web-application-vulnerabilities/unrestricted-access-to-odoo-db-manager
- https://www.odoo.com/documentation/saas-15.3/administration/maintain/odoo_online.html
- https://www.reddit.com/r/Odoo/comments/m0gihw/how_to_secure_the_database_manager_on_a/
- https://www.cybrosys.com/blog/overview-of-database-management-in-odoo-19
---

# odoo-database-manager: Odoo - Database Manager Discovery

> 数据来源：[BiuPoC](https://poc.biu.life/ti/igicrFHgdaWJoqx4AmFkmEYTDUL18rdzC8TIavYoHjPYdJHDHnTNdP6lEzQwTMkK5sPr0m_DatkJCX771N9_fffFGpPE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：odoo-database-manager
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Odoo database manager was discovered.

## PoC

```yaml
id: odoo-database-manager

info:
  name: Odoo - Database Manager Discovery
  author: __Fazal,R3dg33k
  severity: low
  description: Odoo database manager was discovered.
  classification:
    cpe: cpe:2.3:a:odoo:odoo:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: odoo
    product: odoo
    shodan-query:
      - title:"Odoo"
      - http.title:"odoo"
      - cpe:"cpe:2.3:a:odoo:odoo"
    fofa-query: title="odoo"
    google-query: intitle:"odoo"
  tags: panel,odoo,backup,discovery

http:
  - method: GET
    path:
      - '{{BaseURL}}/web/database/manager'

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "<title>Odoo</title>"
          - ".o_database_delete"
        condition: and

      - type: status
        status:
          - 200
# digest: 4b0a00483046022100ca6a0ca66c7b19272f792ff9de876f168491c0df6b469fc3fa6596a90dd89eb2022100e97e90b37136ae4355dd35be4af89557e27810907414e1f4cddf55dd30096c3b:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_odoo-database-manager-odoo-database-manager-discovery.yaml`](../../pocs/2025/2025_odoo-database-manager-odoo-database-manager-discovery.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposed-panels/odoo-database-manager.yaml
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/exposed-panels/odoo-database-manager.yaml
- https://www.tenable.com/plugins/was/114371
- https://www.odoo.com/documentation/19.0/administration.html
- https://www.odoo.com/my/databases
- https://www.odoo.com/forum/help-1/odoo-database-manager-120259
- https://www.invicti.com/web-application-vulnerabilities/unrestricted-access-to-odoo-db-manager
- https://www.odoo.com/documentation/saas-15.3/administration/maintain/odoo_online.html
- https://www.reddit.com/r/Odoo/comments/m0gihw/how_to_secure_the_database_manager_on_a/
- https://www.cybrosys.com/blog/overview-of-database-management-in-odoo-19
