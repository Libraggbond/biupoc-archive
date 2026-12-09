---
title: 'laravel-sanctum-misconfig: Laravel Sanctum - Stateful Domain CSRF Misconfiguration'
cve: ''
severity: 中危
type: ''
vendor: laravel
product: Laravel Sanctum
published: '2026-06-17'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/laravel-sanctum-misconfig.yaml
biupoc_url: https://poc.biu.life/ti/8h35q9fUzg9Qh1D_7qa_SoOEAx97v5ZBn2zbfbFL7Ehe3xqfoCP0uOvWlJqlO_CDEMJ68q2XqSf6ERmVDYEmjCjp01SCq7qL4Q0fGvR3tWM_DjryEDorcWBItg
references: []
---

# laravel-sanctum-misconfig: Laravel Sanctum - Stateful Domain CSRF Misconfiguration

> 数据来源：[BiuPoC](https://poc.biu.life/ti/8h35q9fUzg9Qh1D_7qa_SoOEAx97v5ZBn2zbfbFL7Ehe3xqfoCP0uOvWlJqlO_CDEMJ68q2XqSf6ERmVDYEmjCjp01SCq7qL4Q0fGvR3tWM_DjryEDorcWBItg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Laravel Sanctum
- **收录日期**：2026-06-17
- **PoC 状态**：Public

## 描述

Laravel Sanctum's SPA authentication uses cookie-based session authentication for first-party single-page applications. The /sanctum/csrf-cookie endpoint issues XSRF-TOKEN cookies to requesting origins. When SANCTUM_STATEFUL_DOMAINS is misconfigured with wildcard or overly permissive values, the application responds with CORS headers that permit arbitrary external origins to make credentialed cross-origin requests.

## PoC

```yaml
id: laravel-sanctum-misconfig

info:
  name: Laravel Sanctum - Stateful Domain CSRF Misconfiguration
  author: moamenbasel
  severity: medium
  description: |
    Laravel Sanctum's SPA authentication uses cookie-based session authentication for first-party single-page applications. The /sanctum/csrf-cookie endpoint issues XSRF-TOKEN cookies to requesting origins. When SANCTUM_STATEFUL_DOMAINS is misconfigured with wildcard or overly permissive values, the application responds with CORS headers that permit arbitrary external origins to make credentialed cross-origin requests.
  impact: |
    An attacker can host a malicious page that performs authenticated actions on behalf of any logged-in user who visits it. Exploitable actions include reading sensitive user data, modifying account settings, changing email or password, initiating transactions, or any other operation exposed by Sanctum-protected API endpoints. The attack requires no prior authentication and only needs the victim to visit an attacker-controlled URL while logged in.
  remediation: |
    Restrict SANCTUM_STATEFUL_DOMAINS and SESSION_DOMAIN to only trusted application domains, and configure session cookies with SameSite=Lax or SameSite=Strict to reduce unauthorized cross-site requests. Additionally, ensure config/cors.php does not use wildcard (*) origins when supports_credentials is enabled, allowing only trusted origins for credentialed requests.
  reference:
    - https://laravel.com/docs/11.x/sanctum#spa-authentication
    - https://laravel.com/docs/11.x/sanctum#cors-and-cookies
  metadata:
    verified: true
    max-request: 1
    shodan-query: html:"sanctum.csrf-cookie"
  tags: laravel,sanctum,csrf,misconfig,cors

http:
  - raw:
      - |
        GET /sanctum/csrf-cookie HTTP/1.1
        Host: {{Hostname}}
        Origin: https://evil.oast.pro
        Referer: https://evil.oast.pro

    matchers-condition: and
    matchers:
      - type: word
        part: header
        words:
          - "XSRF-TOKEN"

      - type: regex
        part: header
        regex:
          - "(?i)access-control-allow-origin:\\s*https?://evil\\.oast\\.pro"
          - "(?i)access-control-allow-credentials:\\s*true"
        condition: and

      - type: status
        status:
          - 200
          - 204
# digest: 490a00463044022043113c9efa1921108351fc23edcad54d502fa728a2a148bef54c3790fffe7c8902201ee98c9a5556bb13567eb50234c97fdcc93390103b9a5ca82daed24cd59bfe89:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_laravel-sanctum-misconfig-laravel-sanctum-stateful-domain-csrf-misconfiguration.yaml`](../../pocs/2026/2026_laravel-sanctum-misconfig-laravel-sanctum-stateful-domain-csrf-misconfiguration.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/laravel-sanctum-misconfig.yaml
- 无
