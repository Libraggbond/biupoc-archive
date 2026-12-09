---
title: 'laravel-nova-unauth: Laravel Nova - Unauthenticated Admin Panel Access'
cve: ''
severity: 高危
type: ''
vendor: laravel
product: Laravel Nova
published: '2026-06-17'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/laravel-nova-unauth.yaml
biupoc_url: https://poc.biu.life/ti/pNxK3RbczRrA1i9ppN_WpnO6VVJIWDHaY7WHj4s6bj5FpHmsxvB70jrj06eUED7PL0-aZq7kxuhlSn5SGdI0twwqHHR51ZJSEHi9rW2JT-O6e7b1
references: []
---

# laravel-nova-unauth: Laravel Nova - Unauthenticated Admin Panel Access

> 数据来源：[BiuPoC](https://poc.biu.life/ti/pNxK3RbczRrA1i9ppN_WpnO6VVJIWDHaY7WHj4s6bj5FpHmsxvB70jrj06eUED7PL0-aZq7kxuhlSn5SGdI0twwqHHR51ZJSEHi9rW2JT-O6e7b1) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Laravel Nova
- **收录日期**：2026-06-17
- **PoC 状态**：Public

## 描述

Laravel Nova admin panel is accessible without authentication. Nova provides full CRUD access to application models and database records, making unauthenticated access a critical security risk.

## PoC

```yaml
id: laravel-nova-unauth

info:
  name: Laravel Nova - Unauthenticated Admin Panel Access
  author: moamenbasel
  severity: high
  description: |
    Laravel Nova admin panel is accessible without authentication. Nova provides full CRUD access to application models and database records, making unauthenticated access a critical security risk.
  remediation: |
    Configure Nova's gate method in the NovaServiceProvider to restrict access. Ensure the Gate::define callback in app/Providers/NovaServiceProvider.php properly validates user authorization.
  reference:
    - https://nova.laravel.com/docs/4.0/installation.html#authorizing-nova
  metadata:
    verified: true
    max-request: 2
    shodan-query: html:"nova-resources" html:"laravel"
  tags: laravel,nova,admin,unauth,exposure

http:
  - method: GET
    path:
      - "{{BaseURL}}/nova/dashboards/main"
      - "{{BaseURL}}/nova/resources"

    stop-at-first-match: true

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "Nova.booting"
          - "nova-resources"
        condition: or

      - type: word
        part: body
        words:
          - "nova-login"
          - "/nova/login"
        negative: true

      - type: status
        status:
          - 200
# digest: 490a00463044022000fc65216eee09ba94c9a08ed653eaa4df21510c70051576a85a6897424034760220482eec9012b813f3ada9a2d2bab18155269a3b3cbc4dc117a7d440de1a9bacb0:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_laravel-nova-unauth-laravel-nova-unauthenticated-admin-panel-access.yaml`](../../pocs/2026/2026_laravel-nova-unauth-laravel-nova-unauthenticated-admin-panel-access.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/laravel-nova-unauth.yaml
- 无
