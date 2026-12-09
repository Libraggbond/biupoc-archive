---
title: 'laravel-debug-enabled: Laravel Debug Enabled'
cve: ''
severity: 中危
type: ''
vendor: laravel
product: Laravel
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/laravel-debug-enabled.yaml
biupoc_url: https://poc.biu.life/ti/agk1n5FyDMHNxmwF9B9MLz0HEjCy8l0Xyp8W3iQctd4yLNJdAi1ZIgwnu5ZhO3NCIqOA-fDpsElL
references:
- https://www.acunetix.com/vulnerabilities/web/laravel-debug-mode-enabled/
- https://www.invicti.com/web-vulnerability-scanner/vulnerabilities/laravel-debug-mode-enabled
- https://hacken.io/discover/dangers-of-laravel-debug-mode-enabled/
- https://github.com/zhzyker/CVE-2021-3129
- https://ohdear.app/news-and-updates/making-sure-laravels-debug-mode-is-always-disabled-in-production
- https://beaglesecurity.com/blog/vulnerability/laravel-debug-enabled.html
- https://www.exploit-db.com/exploits/49424
- https://blog.lexfo.fr/laravel-debug-rce.html
- https://nvd.nist.gov/vuln/detail/cve-2021-3129
- https://blogs.jsmon.sh/what-is-laravel-debug-mode-exposure-ways-to-exploit-examples-and-impact/
---

# laravel-debug-enabled: Laravel Debug Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/agk1n5FyDMHNxmwF9B9MLz0HEjCy8l0Xyp8W3iQctd4yLNJdAi1ZIgwnu5ZhO3NCIqOA-fDpsElL) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Laravel
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Laravel with APP_DEBUG set to true is prone to show verbose errors.

## PoC

```yaml
id: laravel-debug-enabled

info:
  name: Laravel Debug Enabled
  author: notsoevilweasel
  severity: medium
  description: |
    Laravel with APP_DEBUG set to true is prone to show verbose errors.
  remediation: |
    Disable Laravel's debug mode by setting APP_DEBUG to false.
  metadata:
    max-request: 1
  tags: debug,laravel,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/_ignition/health-check"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - can_execute_commands

      - type: status
        status:
          - 200
# digest: 4b0a00483046022100f7ad81d93311f60c637be3322a011f6787545c6873ff79b167a74b77aa711fa6022100cb2855da07b55a357f77facccdd7d7dcc143728080dbd3019e9079b0c67c90b5:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_laravel-debug-enabled-laravel-debug-enabled.yaml`](../../pocs/2025/2025_laravel-debug-enabled-laravel-debug-enabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/laravel-debug-enabled.yaml
- https://www.acunetix.com/vulnerabilities/web/laravel-debug-mode-enabled/
- https://www.invicti.com/web-vulnerability-scanner/vulnerabilities/laravel-debug-mode-enabled
- https://hacken.io/discover/dangers-of-laravel-debug-mode-enabled/
- https://github.com/zhzyker/CVE-2021-3129
- https://ohdear.app/news-and-updates/making-sure-laravels-debug-mode-is-always-disabled-in-production
- https://beaglesecurity.com/blog/vulnerability/laravel-debug-enabled.html
- https://www.exploit-db.com/exploits/49424
- https://blog.lexfo.fr/laravel-debug-rce.html
- https://nvd.nist.gov/vuln/detail/cve-2021-3129
- https://blogs.jsmon.sh/what-is-laravel-debug-mode-exposure-ways-to-exploit-examples-and-impact/
