---
title: 'php-debugbar-exposure: Php Debug Bar - Exposure'
cve: ''
severity: 高危
type: ''
vendor: ''
product: php debug bar
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/php-debugbar-exposure.yaml
biupoc_url: https://poc.biu.life/ti/Bzq-gZwOnc0jBgio77i30voIr2Mtc4ig19UFKbd8FuJEbaqAssqs_lNZXKYh2H5oJdRlxXkC8QCnN-D5XEGm
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/php-debugbar-exposure.yaml
- https://samshadow.medium.com/unveiling-vulnerabilities-php-debug-bar-exposes-sensitive-information-ca341267fe33
- https://s4e.io/tools/php-debug-bar-exposure-scanner
- https://www.acunetix.com/vulnerabilities/web/php-debug-bar-enabled/
- https://www.tenable.com/plugins/was/113975
- https://github.com/php-debugbar/php-debugbar
- https://php-debugbar.com/
- https://github.com/fruitcake/laravel-debugbar
- https://hackerone.com/reports/1883806
- https://medium.com/@jonathanbouman/laravel-debug-mode-left-on-at-zouikwatzeggen-nl-948a7365409f
---

# php-debugbar-exposure: Php Debug Bar - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Bzq-gZwOnc0jBgio77i30voIr2Mtc4ig19UFKbd8FuJEbaqAssqs_lNZXKYh2H5oJdRlxXkC8QCnN-D5XEGm) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：php debug bar
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

The DebugBar integrates easily into projects and can display profiling data from any part of your application.This template detects exposed PHP Debug Bars by looking for known response bodies and the `phpdebugbar-id` in headers.

## PoC

```yaml
id: php-debugbar-exposure

info:
  name: Php Debug Bar - Exposure
  author: ritikchaddha,pdteam,DhiyaneshDk,geeknik
  severity: high
  description: |
    The DebugBar integrates easily into projects and can display profiling data from any part of your application.This template detects exposed PHP Debug Bars by looking for known response bodies and the `phpdebugbar-id` in headers.
  reference:
    - https://hackerone.com/reports/1883806
    - http://phpdebugbar.com/
    - https://github.com/maximebf/php-debugbar
  metadata:
    verified: true
    max-request: 2
    shodan-query: html:"phpdebugbar"
  tags: misconfig,php,phpdebug,exposure,debug,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"
      - "{{BaseURL}}/_debugbar/open"

    stop-at-first-match: true
    matchers:
      - type: dsl
        dsl:
          - 'contains_all(body, "phpdebugbar", "widget") && status_code == 200'
          - 'contains(header, "phpdebugbar-id")'
          - 'contains_all(body, "\"utime\"","\"datetime\"","{\"id") && contains(content_type, "application/json")'
        condition: or
# digest: 4a0a0047304502205bd89db89e59c60cbe2d67897e2de6173ac9a8569b8a37f0175fd2ebf67f231d0221009401028add4df195443d94ef39005ce81e9cd1424aaf6aabb6489cf85aa96709:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_php-debugbar-exposure-php-debug-bar-exposure.yaml`](../../pocs/2025/2025_php-debugbar-exposure-php-debug-bar-exposure.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/php-debugbar-exposure.yaml
- https://samshadow.medium.com/unveiling-vulnerabilities-php-debug-bar-exposes-sensitive-information-ca341267fe33
- https://s4e.io/tools/php-debug-bar-exposure-scanner
- https://www.acunetix.com/vulnerabilities/web/php-debug-bar-enabled/
- https://www.tenable.com/plugins/was/113975
- https://github.com/php-debugbar/php-debugbar
- https://php-debugbar.com/
- https://github.com/fruitcake/laravel-debugbar
- https://hackerone.com/reports/1883806
- https://medium.com/@jonathanbouman/laravel-debug-mode-left-on-at-zouikwatzeggen-nl-948a7365409f
