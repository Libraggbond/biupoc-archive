---
title: 'laravel-debug-error: Larvel Debug Method Enabled'
cve: ''
severity: 中危
type: ''
vendor: laravel
product: laravel
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/laravel-debug-error.yaml
biupoc_url: https://poc.biu.life/ti/Uw_n8GCWxsOticEGlXe5u_ie1FNV197hog_czk1ZtvTePCw1-6Wn-NtKqK_ToqMEhg3K-mSHSVrSaoC7eUhSM9mnnsk
references:
- https://www.acunetix.com/vulnerabilities/web/laravel-debug-mode-enabled/
- https://hacken.io/discover/dangers-of-laravel-debug-mode-enabled/
- https://www.invicti.com/web-application-vulnerabilities/laravel-debug-mode-enabled
- https://beaglesecurity.com/blog/vulnerability/laravel-debug-enabled.html
- https://blog.lexfo.fr/laravel-debug-rce.html
- https://www.exploit-db.com/exploits/49424
- https://blogs.jsmon.sh/what-is-laravel-debug-mode-exposure-ways-to-exploit-examples-and-impact/
- https://securinglaravel.com/security-tip-disable-debug-mode-on/
- https://github.com/laravel/framework/issues/35880
- https://beaglesecurity.com/blog/web-application-vulnerabilities-index.html
---

# laravel-debug-error: Larvel Debug Method Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Uw_n8GCWxsOticEGlXe5u_ie1FNV197hog_czk1ZtvTePCw1-6Wn-NtKqK_ToqMEhg3K-mSHSVrSaoC7eUhSM9mnnsk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：laravel
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Larvel Debug method is enabled.

## PoC

```yaml
id: laravel-debug-error

info:
  name: Larvel Debug Method Enabled
  author: dhiyaneshDK
  severity: medium
  description: Larvel Debug method is enabled.
  metadata:
    max-request: 1
  tags: debug,laravel,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"
      - "{{BaseURL}}///////this-should-not-exist,.<>!@#$%^&*()_+"
      - "{{BaseURL}}/%00"

    stop-at-first-match: true
    matchers-condition: and
    matchers:
      - type: word
        words:
          - <title>Whoops! There was an error
# digest: 4a0a004730450220271456fdd04d88fe0b445338f15cb03f02e4710d8930351a08cf6ab4fae1301a022100d2047a4f27cde7c9112ac9889720885b6472d068d7e69ff0262c8596157b96ae:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_laravel-debug-error-larvel-debug-method-enabled.yaml`](../../pocs/2025/2025_laravel-debug-error-larvel-debug-method-enabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/laravel-debug-error.yaml
- https://www.acunetix.com/vulnerabilities/web/laravel-debug-mode-enabled/
- https://hacken.io/discover/dangers-of-laravel-debug-mode-enabled/
- https://www.invicti.com/web-application-vulnerabilities/laravel-debug-mode-enabled
- https://beaglesecurity.com/blog/vulnerability/laravel-debug-enabled.html
- https://blog.lexfo.fr/laravel-debug-rce.html
- https://www.exploit-db.com/exploits/49424
- https://blogs.jsmon.sh/what-is-laravel-debug-mode-exposure-ways-to-exploit-examples-and-impact/
- https://securinglaravel.com/security-tip-disable-debug-mode-on/
- https://github.com/laravel/framework/issues/35880
- https://beaglesecurity.com/blog/web-application-vulnerabilities-index.html
