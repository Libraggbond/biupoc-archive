---
title: 'unauth-ldap-account-manager: Unauthenticated LDAP Account Manager'
cve: ''
severity: 中危
type: ''
vendor: ldap-account-manager
product: LDAP Account Manager
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/unauth-ldap-account-manager.yaml
biupoc_url: https://poc.biu.life/ti/5pKnf0EBZslFMMUtVbdNcWHCDUP3A386-vIzE2RXqTNUkS39csvbhoXCKPprbK8wlvSHlex3T5uJrqwSvlNSeX0d9S326rORqqRTu9bw
references:
- https://github.com/LDAPAccountManager/lam
- https://www.ldap-account-manager.org/
- https://nvd.nist.gov/vuln/detail/CVE-2024-23333
- https://github.security.telekom.com/2025/01/ldap-account-amanger-rce-cve-2024-23333.html
- https://github.com/LDAPAccountManager/lam/security/advisories/GHSA-fm9w-7m7v-wxqv
- https://github.com/LDAPAccountManager/lam/security/advisories/GHSA-wxf8-9x99-6gp4
- https://www.ldap-account-manager.org/static/doc/manual/index.html
- https://devolutions.net/blog/why-active-directory-ldap-unauthenticated-binds-should-be-disabled-and-how-to-do-it/
- https://github.com/LDAPAccountManager/lam/issues/170
- https://www.linkedin.com/posts/dhruv-mankad-5877a28a_bug-bugs-bugbounty-activity-7245698873074106368-6BiY
---

# unauth-ldap-account-manager: Unauthenticated LDAP Account Manager

> 数据来源：[BiuPoC](https://poc.biu.life/ti/5pKnf0EBZslFMMUtVbdNcWHCDUP3A386-vIzE2RXqTNUkS39csvbhoXCKPprbK8wlvSHlex3T5uJrqwSvlNSeX0d9S326rORqqRTu9bw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：LDAP Account Manager
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

LDAP Account Manager is exposed to external users.

## PoC

```yaml
id: unauth-ldap-account-manager

info:
  name: Unauthenticated LDAP Account Manager
  author: tess
  severity: medium
  description: LDAP Account Manager is exposed to external users.
  classification:
    cpe: cpe:2.3:a:ldap-account-manager:ldap_account_manager:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: ldap-account-manager
    product: ldap_account_manager
    shodan-query: http.title:"LDAP Account Manager"
  tags: ldap,misconfig,unauth,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/templates/config/profmanage.php'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - 'LDAP Account Manager'
          - 'Profile management'
          - 'Add profile'
        condition: and

      - type: word
        part: header
        words:
          - "text/html"

      - type: status
        status:
          - 200
# digest: 490a004630440220799890c8856b02386b97da2aaabbe511af29885a8556277782a9f793fbd76df202201e2c739bfd0d9135faad4a5b6b2e8d94d6f234b0ea33801d2671cef429e228a1:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_unauth-ldap-account-manager-unauthenticated-ldap-account-manager.yaml`](../../pocs/2025/2025_unauth-ldap-account-manager-unauthenticated-ldap-account-manager.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/unauth-ldap-account-manager.yaml
- https://github.com/LDAPAccountManager/lam
- https://www.ldap-account-manager.org/
- https://nvd.nist.gov/vuln/detail/CVE-2024-23333
- https://github.security.telekom.com/2025/01/ldap-account-amanger-rce-cve-2024-23333.html
- https://github.com/LDAPAccountManager/lam/security/advisories/GHSA-fm9w-7m7v-wxqv
- https://github.com/LDAPAccountManager/lam/security/advisories/GHSA-wxf8-9x99-6gp4
- https://www.ldap-account-manager.org/static/doc/manual/index.html
- https://devolutions.net/blog/why-active-directory-ldap-unauthenticated-binds-should-be-disabled-and-how-to-do-it/
- https://github.com/LDAPAccountManager/lam/issues/170
- https://www.linkedin.com/posts/dhruv-mankad-5877a28a_bug-bugs-bugbounty-activity-7245698873074106368-6BiY
