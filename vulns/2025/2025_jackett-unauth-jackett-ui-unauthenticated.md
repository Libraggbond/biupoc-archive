---
title: 'jackett-unauth: Jackett UI - Unauthenticated'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Jackett UI
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/jackett-unauth.yaml
biupoc_url: https://poc.biu.life/ti/OcUzyQpyX_4Mkgbq5SLamn4Olmf_2xwzqOKpIKHawwujUQrA6dZt8NHzXGmlqkai6GHMsyBGQOV8DKZ7
references:
- https://github.com/projectdiscovery/nuclei-templates
- https://s4e.io/tools/jackett-unauthenticated-access-scanner
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.9.4
- https://github.com/projectdiscovery/nuclei-templates/releases
---

# jackett-unauth: Jackett UI - Unauthenticated

> 数据来源：[BiuPoC](https://poc.biu.life/ti/OcUzyQpyX_4Mkgbq5SLamn4Olmf_2xwzqOKpIKHawwujUQrA6dZt8NHzXGmlqkai6GHMsyBGQOV8DKZ7) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Jackett UI
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

The Jackett UI can be accessed without authentication, potentially exposing sensitive information and configuration settings to unauthorized users.

## PoC

```yaml
id: jackett-unauth

info:
  name: Jackett UI - Unauthenticated
  author: ProjectDiscoveryAI
  severity: high
  description: |
    The Jackett UI can be accessed without authentication, potentially exposing sensitive information and configuration settings to unauthorized users.
  metadata:
    verified: true
    max-request: 2
    shodan-query: title:"Jackett"
    fofa-query: title="Jackett"
  tags: unauth,misconfig,exposure,jackett-ui,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/UI/Dashboard"
      - "{{BaseURL}}/jackett/UI/Dashboard"

    stop-at-first-match: true
    matchers-condition: and
    matchers:
      - type: word
        words:
          - "Jackett"
          - "API Key:"
        condition: and

      - type: status
        status:
          - 200
# digest: 4a0a004730450220212a2225297570f7b926ddae5f306d84794736315eae92475b999ae3f324fa6b022100c793991c6100ef6e64da20c15bcee42cbbd1b07398ad81b0656b395995131a13:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_jackett-unauth-jackett-ui-unauthenticated.yaml`](../../pocs/2025/2025_jackett-unauth-jackett-ui-unauthenticated.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/jackett-unauth.yaml
- https://github.com/projectdiscovery/nuclei-templates
- https://s4e.io/tools/jackett-unauthenticated-access-scanner
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.9.4
- https://github.com/projectdiscovery/nuclei-templates/releases
