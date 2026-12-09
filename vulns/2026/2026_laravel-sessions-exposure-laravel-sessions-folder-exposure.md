---
title: 'laravel-sessions-exposure: Laravel Sessions Folder Exposure'
cve: ''
severity: 高危
type: ''
vendor: laravel
product: Laravel
published: '2026-01-24'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/laravel-sessions-exposure.yaml
biupoc_url: https://poc.biu.life/ti/AtHY61cD79k9ruJPSxCtf3BtvRSUBS7bakXSVBpvXK9t_L7MI5wjM-38xMcbt_ozsNDxlUBHkxpc64D2q88TbXJ-mZg
references:
- https://pentest-tools.com/vulnerabilities-exploits/laravel-sessions-folder-exposure_28692
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.8
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/laravel-sessions-exposure.yaml
---

# laravel-sessions-exposure: Laravel Sessions Folder Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/AtHY61cD79k9ruJPSxCtf3BtvRSUBS7bakXSVBpvXK9t_L7MI5wjM-38xMcbt_ozsNDxlUBHkxpc64D2q88TbXJ-mZg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Laravel
- **收录日期**：2026-01-24
- **PoC 状态**：Public

## 描述

Detected unauthenticated access to the Laravel session storage directory, allowing attackers to browse and download session files that may contain active authentication tokens, CSRF tokens, and serialized user data.

## PoC

```yaml
id: laravel-sessions-exposure

info:
  name: Laravel Sessions Folder Exposure
  author: DhiyaneshDk
  severity: high
  description: |
    Detected unauthenticated access to the Laravel session storage directory, allowing attackers to browse and download session files that may contain active authentication tokens, CSRF tokens, and serialized user data.
  metadata:
    max-request: 2
    verified: true
    shodan-query: http.html:"Index of" http.html:"sessions"
    fofa-query: body="Index of" && body="sessions"
  tags: laravel,exposure,misconfig,storage,session,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/storage/framework/sessions/"
      - "{{BaseURL}}/storage/sessions/"

    stop-at-first-match: true

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "Index of"
          - "Parent Directory"
          - "<title>Index of"
          - "Directory listing for"
        condition: or

      - type: status
        status:
          - 200
# digest: 4b0a004830460221008f1e78212f9e8c530c25c96f4602838cc9a5ec269e10c9e0a844f37626d70b42022100a1e3d26cb75210dfd69b619c5dfa49aa41a50d46f11464e85afc7171135756b2:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_laravel-sessions-exposure-laravel-sessions-folder-exposure.yaml`](../../pocs/2026/2026_laravel-sessions-exposure-laravel-sessions-folder-exposure.yaml)


## 参考链接

- https://pentest-tools.com/vulnerabilities-exploits/laravel-sessions-folder-exposure_28692
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.8
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/laravel-sessions-exposure.yaml
