---
title: 'unauth-celery-flower: Celery Flower - Unauthenticated Access'
cve: ''
severity: 高危
type: ''
vendor: flower_project
product: Celery Flower
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/unauth-celery-flower.yaml
biupoc_url: https://poc.biu.life/ti/nYWa1_0lArfVJ6qPwuXgKt9cZXkINgRydq5Kp68jWnOnNVgfXGTduThRcU4wtuFLpoeh3IeUaXOeDk5cwpW26TklMK3qQTpHL1Q
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/unauth-celery-flower.yaml
- https://s4e.io/tools/celery-flower-unauthenticated-access-scanner
- https://vijetareigns.medium.com/how-i-found-and-reported-50-exposed-celery-flower-dashboards-on-shodan-f4de4289630c
- https://hackerone.com/reports/2264960
- https://flower.readthedocs.io/en/latest/auth.html
- https://tprynn.github.io/2022/05/26/flower-vulns.html
- https://www.sentinelone.com/vulnerability-database/cve-2022-30034/
- https://flower.readthedocs.io/en/latest/api.html
- https://github.com/advisories/GHSA-q4qm-xhf9-4p8f
- https://nvd.nist.gov/vuln/detail/cve-2022-30034
---

# unauth-celery-flower: Celery Flower - Unauthenticated Access

> 数据来源：[BiuPoC](https://poc.biu.life/ti/nYWa1_0lArfVJ6qPwuXgKt9cZXkINgRydq5Kp68jWnOnNVgfXGTduThRcU4wtuFLpoeh3IeUaXOeDk5cwpW26TklMK3qQTpHL1Q) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Celery Flower
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Celery Flower was able to be accessed with no authentication requirements in place.

## PoC

```yaml
id: unauth-celery-flower

info:
  name: Celery Flower - Unauthenticated Access
  author: DhiyaneshDK
  severity: high
  description: |
    Celery Flower was able to be accessed with no authentication requirements in place.
  classification:
    cpe: cpe:2.3:a:flower_project:flower:*:*:*:*:*:*:*:*
  metadata:
    max-request: 1
    vendor: flower_project
    product: flower
    shodan-query: http.favicon.hash:-374133142
  tags: celery,flower,unauth,misconfig,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/dashboard'

    matchers-condition: and
    matchers:
      - type: word
        words:
          - /dashboard
          - /tasks
          - github.com/mher/flower
        condition: and

      - type: status
        status:
          - 200
# digest: 4b0a004830460221008abba049be73f730d0ee70747810e000ba093e6fde10cd898b6155ec35343c4d022100b8a3353927e473971f5981e29df4df16f037f630f1620aab55d5d44ec75a2a3d:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_unauth-celery-flower-celery-flower-unauthenticated-access.yaml`](../../pocs/2025/2025_unauth-celery-flower-celery-flower-unauthenticated-access.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/unauth-celery-flower.yaml
- https://s4e.io/tools/celery-flower-unauthenticated-access-scanner
- https://vijetareigns.medium.com/how-i-found-and-reported-50-exposed-celery-flower-dashboards-on-shodan-f4de4289630c
- https://hackerone.com/reports/2264960
- https://flower.readthedocs.io/en/latest/auth.html
- https://tprynn.github.io/2022/05/26/flower-vulns.html
- https://www.sentinelone.com/vulnerability-database/cve-2022-30034/
- https://flower.readthedocs.io/en/latest/api.html
- https://github.com/advisories/GHSA-q4qm-xhf9-4p8f
- https://nvd.nist.gov/vuln/detail/cve-2022-30034
