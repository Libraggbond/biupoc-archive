---
title: 'repetier-unauth: Repetier Server Dashboard - Unauthenticated'
cve: ''
severity: 高危
type: ''
vendor: repetier-server
product: Repetier Server Dashboard
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/repetier-unauth.yaml
biupoc_url: https://poc.biu.life/ti/AWwFLFyu6xUyx-PGKjkN8oYJRwKyFzhxIqXJh2Mf7R--e6b3HhS_1XtGBKj-ba3pAeRO8U8kbEtjYKhrMbHNV0qbdkue2_8KzWQ
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/technologies/repetier/repetier-unauth.yaml
- https://www.repetier-server.com/knowledgebase/securing-repetier-server/
- https://pentest-tools.com/vulnerabilities-exploits/repetier-server-directory-traversal_2774
- https://cybir.com/2023/cve/poc-repetier-server-140/
- https://www.repetier-server.com/knowledgebase/security-advisory/
---

# repetier-unauth: Repetier Server Dashboard - Unauthenticated

> 数据来源：[BiuPoC](https://poc.biu.life/ti/AWwFLFyu6xUyx-PGKjkN8oYJRwKyFzhxIqXJh2Mf7R--e6b3HhS_1XtGBKj-ba3pAeRO8U8kbEtjYKhrMbHNV0qbdkue2_8KzWQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Repetier Server Dashboard
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Repetier Server Dashboard has been exposed.

## PoC

```yaml
id: repetier-unauth

info:
  name: Repetier Server Dashboard - Unauthenticated
  author: ritikchaddha
  severity: high
  description: |
    Repetier Server Dashboard has been exposed.
  classification:
    cpe: cpe:2.3:a:repetier-server:repetier-server:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: repetier-server
    product: repetier-server
    shodan-query: title:"Repetier-Server"
    fofa-query: title="repetier-server"
  tags: repetier,dashboard,unauth,misconfig,intrusive,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/#!/printer/Prusa_I3/print"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - 'Global Settings'
          - 'Edit Profile'
          - 'Logout'
          - 'Clear all Messages'
        condition: and

      - type: status
        status:
          - 200
# digest: 490a0046304402204b1c446e1f93f4b137ea6250ba34ec0b45d9b2dbab6d79480350cace0a395d79022019aa8023636c3971ac6024c55804585ff17d1349dd3aae1f08d276f960c35e4c:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_repetier-unauth-repetier-server-dashboard-unauthenticated.yaml`](../../pocs/2025/2025_repetier-unauth-repetier-server-dashboard-unauthenticated.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/repetier-unauth.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/technologies/repetier/repetier-unauth.yaml
- https://www.repetier-server.com/knowledgebase/securing-repetier-server/
- https://pentest-tools.com/vulnerabilities-exploits/repetier-server-directory-traversal_2774
- https://cybir.com/2023/cve/poc-repetier-server-140/
- https://www.repetier-server.com/knowledgebase/security-advisory/
