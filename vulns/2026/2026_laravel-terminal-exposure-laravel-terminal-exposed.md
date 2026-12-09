---
title: 'laravel-terminal-exposure: Laravel Terminal - Exposed'
cve: ''
severity: 高危
type: ''
vendor: laravel
product: Laravel Terminal
published: '2026-01-24'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/laravel-terminal-exposure.yaml
biupoc_url: https://poc.biu.life/ti/3O-XDKpe_xEkFktKfqcGE1l_pwtqQWnELGrA9QvWXv75Lrb9J7S9KJbIdNt0upVu1jVYnjfkvx-erEW846LBiug
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/laravel-terminal-exposure.yaml
- https://pentest-tools.com/vulnerabilities-exploits/laravel-terminal-exposed_28691
- https://www.acunetix.com/vulnerabilities/web/laravel-terminal-open/
- https://www.invicti.com/web-application-vulnerabilities/laravel-terminal-open
---

# laravel-terminal-exposure: Laravel Terminal - Exposed

> 数据来源：[BiuPoC](https://poc.biu.life/ti/3O-XDKpe_xEkFktKfqcGE1l_pwtqQWnELGrA9QvWXv75Lrb9J7S9KJbIdNt0upVu1jVYnjfkvx-erEW846LBiug) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Laravel Terminal
- **收录日期**：2026-01-24
- **PoC 状态**：Public

## 描述

The web application was built on the Laravel framework, with Laravel Terminal enabled and publicly accessible; this was detected in the production environment and led to disclosure of sensitive application information.

## PoC

```yaml
id: laravel-terminal-exposure

info:
  name: Laravel Terminal - Exposed
  author: pussycat0x
  severity: high
  description: |
    The web application was built on the Laravel framework, with Laravel Terminal enabled and publicly accessible; this was detected in the production environment and led to disclosure of sensitive application information.
  reference:
    - https://github.com/recca0120/laravel-terminal
    - https://www.acunetix.com/vulnerabilities/web/laravel-terminal-open/
  metadata:
    max-request: 1
    verified: false
  tags: laravel,terminal,exposure,misconfig,rce,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/asf/terminal"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "Laravel Terminal"
          - "terminal.endpoint"
        condition: or

      - type: status
        status:
          - 200
# digest: 4a0a004730450221009fa9ce580957f48b1f90efcdda9774da5b818605f59d8e27dbbf68624381c1e102206a474d189e4d30c7369fdec171d3a3c87e86434b08ed78a990cc7a3168dbb234:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_laravel-terminal-exposure-laravel-terminal-exposed.yaml`](../../pocs/2026/2026_laravel-terminal-exposure-laravel-terminal-exposed.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/laravel-terminal-exposure.yaml
- https://pentest-tools.com/vulnerabilities-exploits/laravel-terminal-exposed_28691
- https://www.acunetix.com/vulnerabilities/web/laravel-terminal-open/
- https://www.invicti.com/web-application-vulnerabilities/laravel-terminal-open
