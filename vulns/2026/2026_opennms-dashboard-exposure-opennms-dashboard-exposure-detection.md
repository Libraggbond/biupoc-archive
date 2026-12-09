---
title: 'opennms-dashboard-exposure: OpenNMS Dashboard - Exposure Detection'
cve: ''
severity: 中危
type: ''
vendor: opennms
product: opennms dashboard exposure
published: '2026-01-24'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/opennms-dashboard-exposure.yaml
biupoc_url: https://poc.biu.life/ti/6enHdecYBqIzWom9rmfo7frVx-PQRZ8yqgJ1uKB0uYuRCdHg7hkwwZWQzpiR27rO4EgMF-P212gJPkmnulFqmead5v9Xr1dnwSpmH84
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/opennms-dashboard-exposure.yaml
- https://s4e.io/tools/opennms-dashboard-exposure-detection-scanner
- https://pentest-tools.com/vulnerabilities-exploits/opennms-dashboard-exposure_28671
---

# opennms-dashboard-exposure: OpenNMS Dashboard - Exposure Detection

> 数据来源：[BiuPoC](https://poc.biu.life/ti/6enHdecYBqIzWom9rmfo7frVx-PQRZ8yqgJ1uKB0uYuRCdHg7hkwwZWQzpiR27rO4EgMF-P212gJPkmnulFqmead5v9Xr1dnwSpmH84) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：opennms dashboard exposure
- **收录日期**：2026-01-24
- **PoC 状态**：Public

## 描述

OpenNMS Dashboard exposure was detected. OpenNMS is an enterprise-grade network monitoring platform. Exposed dashboards may reveal sensitive network infrastructure information, monitoring data, alarms, and potentially allow unauthorized access.

## PoC

```yaml
id: opennms-dashboard-exposure

info:
  name: OpenNMS Dashboard - Exposure Detection
  author: ritikchaddha
  severity: medium
  description: |
    OpenNMS Dashboard exposure was detected. OpenNMS is an enterprise-grade network monitoring platform. Exposed dashboards may reveal sensitive network infrastructure information, monitoring data, alarms, and potentially allow unauthorized access.
  reference:
    - https://docs.opennms.com/horizon/35/operation/deep-dive/visualizations/dashboard.html
    - https://docs.opennms.com/horizon/30/operation/user-management/introduction.html
    - https://www.opennms.com/
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N
    cvss-score: 5.3
    cwe-id: CWE-200
    cpe: cpe:2.3:a:opennms:opennms:*:*:*:*:*:*:*:*
  metadata:
    max-request: 3
    vendor: opennms
    product: opennms
    shodan-query: title:"OpenNMS Web Console"
    fofa-query: title="OpenNMS Web Console"
    google-dork: intitle:"OpenNMS Web Console"
  tags: panel,opennms,exposure,dashboard,network-monitoring,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/opennms/index.jsp"
      - "{{BaseURL}}/opennms/dashboard.jsp"
      - "{{BaseURL}}/opennms/"

    stop-at-first-match: true
    redirects: true

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "OpenNMS Web Console"
          - "OpenNMS"
        condition: or

      - type: word
        part: body
        words:
          - "Status"
          - "Dashboard"
          - "Home"
          - "Maps"
        condition: and

      - type: status
        status:
          - 200
# digest: 4a0a0047304502206e7c929e2232d95b0342a50365291be07c98642b6350696129f51541ae4567ac022100c8124a03224b9ef3f3adc0afb742934f710130074e5f3df2b5dec69f69a1685c:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_opennms-dashboard-exposure-opennms-dashboard-exposure-detection.yaml`](../../pocs/2026/2026_opennms-dashboard-exposure-opennms-dashboard-exposure-detection.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/opennms-dashboard-exposure.yaml
- https://s4e.io/tools/opennms-dashboard-exposure-detection-scanner
- https://pentest-tools.com/vulnerabilities-exploits/opennms-dashboard-exposure_28671
