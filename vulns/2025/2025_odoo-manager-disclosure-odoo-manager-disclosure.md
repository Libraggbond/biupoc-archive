---
title: 'odoo-manager-disclosure: odoo manager disclosure'
cve: ''
severity: 低危
type: ''
vendor: ''
product: odoo manager disclosure
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/vulnerability/odoo-manager-disclosure.yaml
biupoc_url: https://poc.biu.life/ti/nv9C4oHHtCOLyn7-bWhR0K0uKQm5SUCgA0h7yQ82jiRE8AdhTUUAZHrE9y6p7Xk3hkYwETjAlNnT
references:
- https://www.odoo.com/security-report
- https://www.invicti.com/web-application-vulnerabilities/unrestricted-access-to-odoo-db-manager
- https://ccb.belgium.be/advisories/warning-critical-unauthenticated-database-manager-exposure-odoo-nixos-patch-immediately
- https://www.odoo.com/forum/help-1/hide-database-manager-228256
- https://www.reddit.com/r/Odoo/comments/m0gihw/how_to_secure_the_database_manager_on_a/
- https://www.odoo.com/security
- https://hackerone.com/odoo
- https://www.odoo.com/forum/help-1/how-to-protect-the-manager-database-url-132434
- https://www.tenable.com/plugins/was/114371
- https://github.com/NixOS/nixpkgs/security/advisories/GHSA-cwmq-6wv5-f3px
- https://nvd.nist.gov/vuln/detail/CVE-2026-25137
- https://discourse.nixos.org/t/security-advisory-database-and-filestore-publicly-accessible-with-default-odoo-configuration-cve-2026-25137/74894
- https://www.acunetix.com/vulnerabilities/web/unrestricted-access-to-odoo-db-manager/
---

# odoo-manager-disclosure: odoo manager disclosure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/nv9C4oHHtCOLyn7-bWhR0K0uKQm5SUCgA0h7yQ82jiRE8AdhTUUAZHrE9y6p7Xk3hkYwETjAlNnT) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：odoo manager disclosure
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

odoo是一套全球开源的ERP/CRM系统，采用python和PostgreSQL开发，功能模块中包括数据库管理，若数据库管理界面未设置Master Password，或者Master Password口令为弱口令,可能会导致数据库被下载、恶意备份甚至删除等危害。FoFa: "Odoo" && title=="Odoo"

## PoC

```yaml
id: odoo-manager-disclosure

info:
  name: odoo manager disclosure
  author: li1u
  severity: info
  verified: true
  description: |-
    odoo是一套全球开源的ERP/CRM系统，采用python和PostgreSQL开发，功能模块中包括数据库管理，若数据库管理界面未设置Master Password，或者Master Password口令为弱口令,
    可能会导致数据库被下载、恶意备份甚至删除等危害。FoFa: "Odoo" && title=="Odoo"
  created: 2023/06/01
  tags: odoo,disclosure

rules:
  r0:
    request:
      method: GET
      path: /web/database/manager
    expression: response.status == 200 && response.body.ibcontains(b'<title>Odoo</title>') && response.body.bcontains(b'Backup Database')
expression: r0()
```

独立文件：[`pocs/2025/2025_odoo-manager-disclosure-odoo-manager-disclosure.yaml`](../../pocs/2025/2025_odoo-manager-disclosure-odoo-manager-disclosure.yaml)


## 参考链接

- 来源：https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/vulnerability/odoo-manager-disclosure.yaml
- https://www.odoo.com/security-report
- https://www.invicti.com/web-application-vulnerabilities/unrestricted-access-to-odoo-db-manager
- https://ccb.belgium.be/advisories/warning-critical-unauthenticated-database-manager-exposure-odoo-nixos-patch-immediately
- https://www.odoo.com/forum/help-1/hide-database-manager-228256
- https://www.reddit.com/r/Odoo/comments/m0gihw/how_to_secure_the_database_manager_on_a/
- https://www.odoo.com/security
- https://hackerone.com/odoo
- https://www.odoo.com/forum/help-1/how-to-protect-the-manager-database-url-132434
- https://www.tenable.com/plugins/was/114371
- https://github.com/NixOS/nixpkgs/security/advisories/GHSA-cwmq-6wv5-f3px
- https://nvd.nist.gov/vuln/detail/CVE-2026-25137
- https://discourse.nixos.org/t/security-advisory-database-and-filestore-publicly-accessible-with-default-odoo-configuration-cve-2026-25137/74894
- https://www.acunetix.com/vulnerabilities/web/unrestricted-access-to-odoo-db-manager/
