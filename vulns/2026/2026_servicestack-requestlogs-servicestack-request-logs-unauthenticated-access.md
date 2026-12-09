---
title: 'servicestack-requestlogs: ServiceStack Request Logs - Unauthenticated Access'
cve: ''
severity: 高危
type: ''
vendor: servicestack
product: ServiceStack Request Logs
published: '2026-01-24'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/logs/servicestack-requestlogs.yaml
biupoc_url: https://poc.biu.life/ti/HQUhirG_7WwJYzLgxkLrStN-yGS3i-__Yy1k_rxaVVjzv0QAmstKhpGxH1IoVHDygiirWNDvJft7vWxM8VbTSorpXTVM44zsur26VIZkwL2M6uSm5Vs
references:
- https://pentest-tools.com/vulnerabilities-exploits/servicestack-request-logs-unauthenticated-access_28669
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/logs/servicestack-requestlogs.yaml
- https://docs.servicestack.net/request-logger
- https://forums.servicestack.net/t/request-logs-401/10238
- https://forums.servicestack.net/t/securing-request-log-ui/4117
- https://stackoverflow.com/questions/25232246/how-to-use-servicestacks-request-logger-without-using-roles
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.8
---

# servicestack-requestlogs: ServiceStack Request Logs - Unauthenticated Access

> 数据来源：[BiuPoC](https://poc.biu.life/ti/HQUhirG_7WwJYzLgxkLrStN-yGS3i-__Yy1k_rxaVVjzv0QAmstKhpGxH1IoVHDygiirWNDvJft7vWxM8VbTSorpXTVM44zsur26VIZkwL2M6uSm5Vs) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：ServiceStack Request Logs
- **收录日期**：2026-01-24
- **PoC 状态**：Public

## 描述

Detected ServiceStack Request Logs endpoint was accessible without authentication.

## PoC

```yaml
id: servicestack-requestlogs

info:
  name: ServiceStack Request Logs - Unauthenticated Access
  author: DhiyaneshDk
  severity: high
  description: |
    Detected ServiceStack Request Logs endpoint was accessible without authentication.
  reference:
    - https://docs.servicestack.net/request-logger
    - https://docs.servicestack.net/admin-ui-profiling
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:N/A:N
    cvss-score: 7.5
    cwe-id: CWE-200
    cpe: cpe:2.3:a:servicestack:servicestack:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 3
    shodan-query: http.html:"ServiceStack"
    fofa-query: body="ServiceStack"
  tags: servicestack,exposure,misconfig,logs,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/requestlogs"
      - "{{BaseURL}}/api/requestlogs"
      - "{{BaseURL}}/json/reply/RequestLogs"

    stop-at-first-match: true

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - '"Results":['
          - '"Usage":{'
        condition: and

      - type: word
        part: content_type
        words:
          - "application/json"

      - type: status
        status:
          - 200
# digest: 4b0a004830460221009bd87431449d218f057e606516200d259b645776a280b53b63e4c37e7eb507fb022100db8bf2eb0330ef7a22c5300d4d083059aca41ba1cb2fe7d42eefbbf0daae1ee6:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_servicestack-requestlogs-servicestack-request-logs-unauthenticated-access.yaml`](../../pocs/2026/2026_servicestack-requestlogs-servicestack-request-logs-unauthenticated-access.yaml)


## 参考链接

- https://pentest-tools.com/vulnerabilities-exploits/servicestack-request-logs-unauthenticated-access_28669
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/logs/servicestack-requestlogs.yaml
- https://docs.servicestack.net/request-logger
- https://forums.servicestack.net/t/request-logs-401/10238
- https://forums.servicestack.net/t/securing-request-log-ui/4117
- https://stackoverflow.com/questions/25232246/how-to-use-servicestacks-request-logger-without-using-roles
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.8
