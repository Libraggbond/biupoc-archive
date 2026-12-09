---
title: 'unauth-temporal-web-ui: Temporal Web UI - Unauthenticated Access'
cve: ''
severity: 高危
type: ''
vendor: temporal
product: temporal web ui
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/unauth-temporal-web-ui.yaml
biupoc_url: https://poc.biu.life/ti/-itfriwCftLzwwq8080nDLErHKlmvjjHS9c-9ounE6YfwK6o3MSWJCrShg80E44STSe8c3sbAnkca9X-qa76_O_OzL-sidS8TypM-4bT2-U
references:
- https://www.youtube.com/watch?v=8s-WHSoG4AQ
- https://s4e.io/tools/temporal-web-ui-unauthenticated-access-scanner
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.5.5
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/unauth-temporal-web-ui.yaml
- https://pages.temporal.io/rs/250-WIU-007/images/intrinsec-temproal-meetup-paris-oct-2023.pdf
- https://www.scribd.com/document/750003702/nykaa
---

# unauth-temporal-web-ui: Temporal Web UI - Unauthenticated Access

> 数据来源：[BiuPoC](https://poc.biu.life/ti/-itfriwCftLzwwq8080nDLErHKlmvjjHS9c-9ounE6YfwK6o3MSWJCrShg80E44STSe8c3sbAnkca9X-qa76_O_OzL-sidS8TypM-4bT2-U) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：temporal web ui
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Temporal Web UI was able to be accessed because no authentication was required

## PoC

```yaml
id: unauth-temporal-web-ui

info:
  name: Temporal Web UI - Unauthenticated Access
  author: ggranjus
  severity: high
  description: |
    Temporal Web UI was able to be accessed because no authentication was required
  reference:
    - https://docs.temporal.io/web-ui
  classification:
    cvss-metrics: CVSS:3.0/AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:N/A:N
    cwe-id: CWE-200
    cpe: cpe:2.3:a:temporal:temporal:*:*:*:*:*:*:*:*
  metadata:
    verified: "true"
    max-request: 2
    shodan-query: http.favicon.hash:557327884
    product: temporal
    vendor: temporal
  tags: misconfig,temporal,unauth,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/favicon.ico"
      - "{{BaseURL}}/api/v1/namespaces/default/workflows?query="

    matchers-condition: and
    matchers:
      - type: dsl
        dsl:
          - "status_code_1 == 200 && (\"44c856843ce2631b1d6968ac11fa9ec4\" == md5(body_1))"

      - type: dsl
        dsl:
          - "contains(body_2, 'nextPageToken') && status_code_2 == 200"
          - "contains(body_2, 'Namespace default is not found.') && status_code_2 == 404"
        condition: or
# digest: 4a0a00473045022100b62e71ffce6227268137d0d4069a21de1d9f93ee34f9585469696aa6b27a6cc102206c37372a591766ce9aec98ab993320164e06788d1308918d9f8fc4535ff63a38:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_unauth-temporal-web-ui-temporal-web-ui-unauthenticated-access.yaml`](../../pocs/2025/2025_unauth-temporal-web-ui-temporal-web-ui-unauthenticated-access.yaml)


## 参考链接

- https://www.youtube.com/watch?v=8s-WHSoG4AQ
- https://s4e.io/tools/temporal-web-ui-unauthenticated-access-scanner
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.5.5
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/unauth-temporal-web-ui.yaml
- https://pages.temporal.io/rs/250-WIU-007/images/intrinsec-temproal-meetup-paris-oct-2023.pdf
- https://www.scribd.com/document/750003702/nykaa
