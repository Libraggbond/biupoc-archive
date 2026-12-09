---
title: 'doris-dashboard: Doris Dashboard - Exposed'
cve: ''
severity: 中危
type: ''
vendor: ''
product: Doris Dashboard
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/doris-dashboard.yaml
biupoc_url: https://poc.biu.life/ti/PjRq08FD1NYN164k3uCqN1PQC0YMuod4U6J5LS0tD73IjPu8mVUkXOZIJyhPFnZh4Up2TRAiiur1
references:
- https://www.scribd.com/document/750003702/nykaa
- https://doris.apache.org/docs/3.x/admin-manual/maint-monitor/monitor-alert/
- https://grafana.com/grafana/dashboards/9734-doris-overview/
- https://docs.velodb.io/enterprise/4.x/doris-manager-guide/monitor-and-alerting/doris-monitor
- https://github.com/apache/doris/issues/60270
- https://docs.escape.tech/documentation/reference/vulnerabilities/doris_default_login/
---

# doris-dashboard: Doris Dashboard - Exposed

> 数据来源：[BiuPoC](https://poc.biu.life/ti/PjRq08FD1NYN164k3uCqN1PQC0YMuod4U6J5LS0tD73IjPu8mVUkXOZIJyhPFnZh4Up2TRAiiur1) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Doris Dashboard
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Unauthorized access to the Doris Dashboard.

## PoC

```yaml
id: doris-dashboard

info:
  name: Doris Dashboard - Exposed
  author: ritikchaddha
  severity: medium
  description: Unauthorized access to the Doris Dashboard.
  metadata:
    verified: true
    max-request: 1
    shodan-query: http.favicon.hash:24048806
  tags: doris,exposure,unauth,logs,misconfig,discovery

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - 'Doris</title>'
          - 'CPU Profile</a>'
          - 'Heap Profile</a>'
        condition: and

      - type: status
        status:
          - 200
# digest: 4a0a004730450220172eb2b8bc1354ad132cca316514fd0e782cb417416c985328652864d7686809022100d081d60ebb91ef72bebb55059bf133a97e3c6d3de0997a14a4f2fc41fdc25c54:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_doris-dashboard-doris-dashboard-exposed.yaml`](../../pocs/2025/2025_doris-dashboard-doris-dashboard-exposed.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/doris-dashboard.yaml
- https://www.scribd.com/document/750003702/nykaa
- https://doris.apache.org/docs/3.x/admin-manual/maint-monitor/monitor-alert/
- https://grafana.com/grafana/dashboards/9734-doris-overview/
- https://docs.velodb.io/enterprise/4.x/doris-manager-guide/monitor-and-alerting/doris-monitor
- https://github.com/apache/doris/issues/60270
- https://docs.escape.tech/documentation/reference/vulnerabilities/doris_default_login/
