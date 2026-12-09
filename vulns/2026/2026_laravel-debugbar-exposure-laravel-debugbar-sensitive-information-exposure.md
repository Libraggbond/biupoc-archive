---
title: 'laravel-debugbar-exposure: Laravel Debugbar - Sensitive Information Exposure'
cve: ''
severity: 中危
type: ''
vendor: laravel
product: Laravel Debugbar
published: '2026-06-17'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/laravel-debugbar-exposure.yaml
biupoc_url: https://poc.biu.life/ti/gsYhfpogeKd_4TrXKK1URFjtMxMHqFZXNTz7Lo4WnSJBT6nc7jAD1erZ-bt4XndKWdSArXmaWITApiFkNnLYn1el1Mzm6a_MKlCrEygZFvrpXkcFhw
references: []
---

# laravel-debugbar-exposure: Laravel Debugbar - Sensitive Information Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/gsYhfpogeKd_4TrXKK1URFjtMxMHqFZXNTz7Lo4WnSJBT6nc7jAD1erZ-bt4XndKWdSArXmaWITApiFkNnLYn1el1Mzm6a_MKlCrEygZFvrpXkcFhw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Laravel Debugbar
- **收录日期**：2026-06-17
- **PoC 状态**：Public

## 描述

Laravel Debugbar (barryvdh/laravel-debugbar) was detected as enabled and publicly accessible. When left active in production, it exposes SQL queries, request data, session variables, mail logs, and application internals to any visitor.

## PoC

```yaml
id: laravel-debugbar-exposure

info:
  name: Laravel Debugbar - Sensitive Information Exposure
  author: moamenbasel
  severity: medium
  description: |
    Laravel Debugbar (barryvdh/laravel-debugbar) was detected as enabled and publicly accessible. When left active in production, it exposes SQL queries, request data, session variables, mail logs, and application internals to any visitor.
  remediation: |
    Disable Laravel Debugbar in production by setting DEBUGBAR_ENABLED=false in the .env file or removing the package from production dependencies.
  reference:
    - https://github.com/barryvdh/laravel-debugbar
    - https://laravel.com/docs/10.x/configuration#environment-configuration
  metadata:
    verified: true
    max-request: 1
    shodan-query: html:"_debugbar"
  tags: laravel,debugbar,misconfig,exposure

http:
  - method: GET
    path:
      - "{{BaseURL}}/_debugbar/open"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "debugbar"

      - type: word
        part: content_type
        words:
          - "application/json"

      - type: status
        status:
          - 200
# digest: 4b0a00483046022100ed4ea13ab37e52cf6132b85b1795ff3e4786e1e21bf2d41054ecc1607744aae1022100be60b4416a443733889d79bbb9f12ce217c886f85a70fa1f2a7b084731e1473d:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_laravel-debugbar-exposure-laravel-debugbar-sensitive-information-exposure.yaml`](../../pocs/2026/2026_laravel-debugbar-exposure-laravel-debugbar-sensitive-information-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/laravel-debugbar-exposure.yaml
- 无
