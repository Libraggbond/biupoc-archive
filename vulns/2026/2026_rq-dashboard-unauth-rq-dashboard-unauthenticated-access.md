---
title: 'rq-dashboard-unauth: RQ Dashboard - Unauthenticated Access'
cve: ''
severity: 中危
type: ''
vendor: parallels
product: rq-dashboard
published: '2026-12-08'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/rq-dashboard-unauth.yaml
biupoc_url: https://poc.biu.life/ti/bcRl7RHuG0_B9vFjydTDyXPQOJvNWuYoN3bz9hQ3KxprrmKBey0vHFoel-yJXjx2_pRQGr67h2dEr-MVLZriBTvd7k5qEi1j
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/rq-dashboard-unauth.yaml
---

# rq-dashboard-unauth: RQ Dashboard - Unauthenticated Access

> 数据来源：[BiuPoC](https://poc.biu.life/ti/bcRl7RHuG0_B9vFjydTDyXPQOJvNWuYoN3bz9hQ3KxprrmKBey0vHFoel-yJXjx2_pRQGr67h2dEr-MVLZriBTvd7k5qEi1j) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：rq-dashboard
- **收录日期**：2026-12-08
- **PoC 状态**：Public

## 描述

RQ Dashboard, the web front-end for RQ (Redis Queue), has no authentication unless HTTP Basic Auth is configured with --username and --password. An unauthenticated instance lets anyone view queues, workers and job details including function arguments and tracebacks, and requeue, cancel or delete jobs.

## PoC

```yaml
id: rq-dashboard-unauth

info:
  name: RQ Dashboard - Unauthenticated Access
  author: franco944796
  severity: medium
  description: |
    RQ Dashboard, the web front-end for RQ (Redis Queue), has no authentication unless HTTP Basic Auth is configured with --username and --password. An unauthenticated instance lets anyone view queues, workers and job details including function arguments and tracebacks, and requeue, cancel or delete jobs.
  remediation: |
    Start RQ Dashboard with --username and --password, or integrate it into an application that enforces authentication, and do not expose it to untrusted networks.
  reference:
    - https://github.com/Parallels/rq-dashboard
    - https://pypi.org/project/rq-dashboard/
  classification:
    cwe-id: CWE-306
  metadata:
    verified: true
    max-request: 2
    vendor: parallels
    product: rq-dashboard
  tags: rq,rq-dashboard,redis,queue,exposure,misconfig,unauth

http:
  - method: GET
    path:
      - "{{BaseURL}}"
      - "{{BaseURL}}/0/data/queues.json"

    matchers:
      - type: dsl
        dsl:
          - 'status_code_1 == 200 && contains(body_1, "<title>RQ dashboard</title>")'
          - 'status_code_2 == 200 && contains(body_2, "\"queues\":")'
          - 'contains(content_type_2, "application/json")'
        condition: and
# digest: 490a0046304402206c109471961b3ea9ab5e03cd1a83d1d27272dd0ff0c67a07de275fcc9804f0b40220359b297caf571ae394b89829a8d5f5432dc77d6d805b2fce1ea1b0ed121a9bf8:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_rq-dashboard-unauth-rq-dashboard-unauthenticated-access.yaml`](../../pocs/2026/2026_rq-dashboard-unauth-rq-dashboard-unauthenticated-access.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/rq-dashboard-unauth.yaml
