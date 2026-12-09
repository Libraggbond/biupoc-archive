---
title: 'grav-register-admin: Grav Register Admin User - Detect'
cve: ''
severity: 高危
type: ''
vendor: getgrav
product: Grav Register Admin
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/grav-register-admin.yaml
biupoc_url: https://poc.biu.life/ti/KeRl6gaAl0F_giZVrV-itin8hwMlf8QdwNdKxjjP8dqQ7fV27tACi34FL4_h1Pc58Bn5MgiM3BOzlMslQ093iT-QnjQ
references:
- https://s4e.io/tools/grav-register-admin-user-security-misconfiguration-scanner
- https://github.com/projectdiscovery/nuclei-templates/commits?after=1a89416685a140ffa32cce81149c0df9762495cf+104
- https://discourse.getgrav.org/t/detect-if-admin-is-logged-in/3057
- https://github.com/getgrav/grav-plugin-admin/issues/931
- https://www.sentinelone.com/vulnerability-database/cve-2021-21425/
- https://discourse.getgrav.org/t/can-not-register-admin-user/3863
- https://hub.docker.com/r/mjstealey/grav-admin
- https://learn.getgrav.org/18/admin-panel/accounts/users
- https://github.com/getgrav/grav/security/advisories/GHSA-cjcp-qxvg-4rjm
- https://www.redpacketsecurity.com/shodan-dorks-dorks-for-shodan-a-powerful-tool-used-to-search-for-internet-connected-devices/
---

# grav-register-admin: Grav Register Admin User - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/KeRl6gaAl0F_giZVrV-itin8hwMlf8QdwNdKxjjP8dqQ7fV27tACi34FL4_h1Pc58Bn5MgiM3BOzlMslQ093iT-QnjQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Grav Register Admin
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Exposed Grav admin user register page.

## PoC

```yaml
id: grav-register-admin

info:
  name: Grav Register Admin User - Detect
  author: DhiyaneshDk
  severity: high
  description: Exposed Grav admin user register page.
  classification:
    cpe: cpe:2.3:a:getgrav:grav_admin:*:*:*:*:grav:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: getgrav
    product: grav_admin
    shodan-query: title:"Grav Register Admin User"
  tags: grav,register,admin,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/admin"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - 'Grav Register Admin User | Grav'
          - 'admin accounts'
        condition: and

      - type: status
        status:
          - 200
# digest: 490a0046304402201116d5489e0804274884983a49ef541b79dbed3e09328ef3ab6c94bcf6e26fc80220483fc0c82258eafbbc51da714d10296b44f84ab4c5b7a587245e43b5934e737f:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_grav-register-admin-grav-register-admin-user-detect.yaml`](../../pocs/2025/2025_grav-register-admin-grav-register-admin-user-detect.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/grav-register-admin.yaml
- https://s4e.io/tools/grav-register-admin-user-security-misconfiguration-scanner
- https://github.com/projectdiscovery/nuclei-templates/commits?after=1a89416685a140ffa32cce81149c0df9762495cf+104
- https://discourse.getgrav.org/t/detect-if-admin-is-logged-in/3057
- https://github.com/getgrav/grav-plugin-admin/issues/931
- https://www.sentinelone.com/vulnerability-database/cve-2021-21425/
- https://discourse.getgrav.org/t/can-not-register-admin-user/3863
- https://hub.docker.com/r/mjstealey/grav-admin
- https://learn.getgrav.org/18/admin-panel/accounts/users
- https://github.com/getgrav/grav/security/advisories/GHSA-cjcp-qxvg-4rjm
- https://www.redpacketsecurity.com/shodan-dorks-dorks-for-shodan-a-powerful-tool-used-to-search-for-internet-connected-devices/
