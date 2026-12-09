---
title: 'laravel-horizon-unauth: Laravel Horizon Dashboard - Unauthenticated'
cve: ''
severity: 中危
type: ''
vendor: laravel
product: Laravel Horizon
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/laravel-horizon-unauth.yaml
biupoc_url: https://poc.biu.life/ti/q595_82Bk4Fv5g4XZTBSEGozPlMGmUS2-JR3ihHC7UgIgSr-II_hcjiVwvFUWiOYoWlrKir30yUzHmPwA25AaPclHDRmnUoFLefIKAV2vg
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfigurations/laravel-horizon-unauth.yaml
- https://s4e.io/tools/laravel-horizon-dashboard-unauthenticated-access-scanner
- https://www.memcyber.com/disclosures/laravel-horizon-dashboard-unauthenticated-full-access
- https://www.tenable.com/plugins/was/114404
- https://www.acunetix.com/vulnerabilities/web/laravel-horizon-open/
- https://laracasts.com/discuss/channels/laravel/horizon-auto-redirect-if-unauthenticated
- https://github.com/laravel/horizon/issues/91
- https://stefanzweifel.dev/posts/2020/02/03/use-basic-authentication-to-protect-the-laravel-horizon-dashboard/
- https://laravel.com/docs/13.x/horizon#dashboard-authorization
- https://github.com/projectdiscovery/nuclei-templates/commits?after=9305f5257d7dcbc90acf390e2f14f971c025e871+34
---

# laravel-horizon-unauth: Laravel Horizon Dashboard - Unauthenticated

> 数据来源：[BiuPoC](https://poc.biu.life/ti/q595_82Bk4Fv5g4XZTBSEGozPlMGmUS2-JR3ihHC7UgIgSr-II_hcjiVwvFUWiOYoWlrKir30yUzHmPwA25AaPclHDRmnUoFLefIKAV2vg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Laravel Horizon
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Laravel Horizon Dashboard unauthenticated was detected.

## PoC

```yaml
id: laravel-horizon-unauth

info:
  name: Laravel Horizon Dashboard - Unauthenticated
  author: vagnerd
  severity: medium
  description: |
    Laravel Horizon Dashboard unauthenticated was detected.
  remediation: |
    - Configure Authentication in Laravel Horizon.
  reference:
    - https://github.com/laravel/horizon
    - https://laravel.com/docs/10.x/horizon#dashboard-authorization
  classification:
    cvss-metrics: CVSS:3.0/AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:N/A:N
    cvss-score: 5.3
    cwe-id: CWE-200
  metadata:
    verified: true
    max-request: 2
    shodan-query: http.favicon.hash:450899026
  tags: laravel,unauth,dashboard,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/api/stats"
      - "{{BaseURL}}/horizon/api/stats"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "queueWithMaxRuntime"
          - "recentJobs"
          - "status"
        condition: and

      - type: word
        part: header
        words:
          - "application/json"

      - type: status
        status:
          - 200
# digest: 4a0a00473045022024c21e30315296638d669c7ebf8f29f80bf56b0c3be8f6bed487b507afd4183d02210081842072386198c81713a9e349c8e6a9485f4dc761e3b338911644dd6b792386:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_laravel-horizon-unauth-laravel-horizon-dashboard-unauthenticated.yaml`](../../pocs/2025/2025_laravel-horizon-unauth-laravel-horizon-dashboard-unauthenticated.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/laravel-horizon-unauth.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfigurations/laravel-horizon-unauth.yaml
- https://s4e.io/tools/laravel-horizon-dashboard-unauthenticated-access-scanner
- https://www.memcyber.com/disclosures/laravel-horizon-dashboard-unauthenticated-full-access
- https://www.tenable.com/plugins/was/114404
- https://www.acunetix.com/vulnerabilities/web/laravel-horizon-open/
- https://laracasts.com/discuss/channels/laravel/horizon-auto-redirect-if-unauthenticated
- https://github.com/laravel/horizon/issues/91
- https://stefanzweifel.dev/posts/2020/02/03/use-basic-authentication-to-protect-the-laravel-horizon-dashboard/
- https://laravel.com/docs/13.x/horizon#dashboard-authorization
- https://github.com/projectdiscovery/nuclei-templates/commits?after=9305f5257d7dcbc90acf390e2f14f971c025e871+34
