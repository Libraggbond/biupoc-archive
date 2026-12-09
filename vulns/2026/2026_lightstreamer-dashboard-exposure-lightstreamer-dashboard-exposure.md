---
title: 'lightstreamer-dashboard-exposure: Lightstreamer Dashboard Exposure'
cve: ''
severity: 中危
type: ''
vendor: ''
product: Lightstreamer Dashboard Exposure
published: '2026-01-16'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/lightstreamer-dashboard-exposure.yaml
biupoc_url: https://poc.biu.life/ti/UfCWTmIfurrTzznIrrvI9dyVSS_nyCGyFd5ZzWLDVrHkVHH2op_g0Lp8fJP4-x7owVGmsjWuylxXyGU6IV8P9BcT_mJx
references:
- https://pentest-tools.com/vulnerabilities-exploits/lightstreamer-dashboard-exposure_28589
- https://blog.lightstreamer.com/2022/03/lightstreamer-monitoring-integration.html
- https://lightstreamer.com/ls-server/latest/docs/General%20Concepts.pdf
- https://lightstreamer.com/blog/lightstreamer-helm-chart-deploy-real-time-streaming-on-kubernetes/
- https://github.com/Lightstreamer/helm-charts
- https://demos.lightstreamer.com/MonitorDemo/
- https://lightstreamer.com/products/lightstreamer/
- http://pushdev5.telecomdigital.cc/dashboard/
- https://push.lightstreamer.com/
- https://lightstreamer.com/
---

# lightstreamer-dashboard-exposure: Lightstreamer Dashboard Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/UfCWTmIfurrTzznIrrvI9dyVSS_nyCGyFd5ZzWLDVrHkVHH2op_g0Lp8fJP4-x7owVGmsjWuylxXyGU6IV8P9BcT_mJx) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Lightstreamer Dashboard Exposure
- **收录日期**：2026-01-16
- **PoC 状态**：Public

## 描述

Detected exposed Lightstreamer Server dashboard that may reveal server configuration,real-time monitoring data, session information, and internal infrastructure details.

## PoC

```yaml
id: lightstreamer-dashboard-exposure

info:
  name: Lightstreamer Dashboard Exposure
  author: DhiyaneshDk
  severity: medium
  description: |
    Detected exposed Lightstreamer Server dashboard that may reveal server configuration,real-time monitoring data, session information, and internal infrastructure details.
  reference:
    - https://lightstreamer.com/
    - https://lightstreamer.com/docs/ls-server/latest/Dashboard%20and%20Monitoring.html
  metadata:
    verified: true
    max-request: 2
    shodan-query: html:"lightstreamer"
  tags: exposure,lightstreamer,dashboard,misconfig,unauth,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/dashboard/"
      - "{{BaseURL}}/lightstreamer/dashboard/"

    stop-at-first-match: true

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "Lightstreamer Monitoring Dashboard"
          - "performance"
        condition: and
        case-insensitive: true

      - type: status
        status:
          - 200
# digest: 490a0046304402205d5e6e7b8bde547296b4d4890b7b5ba710a558e1031689a48662dd55ee7bd8c902205fd995e7e2928259387f5db35dc458220cf921d12980b6220b450abcf1eab0c0:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_lightstreamer-dashboard-exposure-lightstreamer-dashboard-exposure.yaml`](../../pocs/2026/2026_lightstreamer-dashboard-exposure-lightstreamer-dashboard-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/lightstreamer-dashboard-exposure.yaml
- https://pentest-tools.com/vulnerabilities-exploits/lightstreamer-dashboard-exposure_28589
- https://blog.lightstreamer.com/2022/03/lightstreamer-monitoring-integration.html
- https://lightstreamer.com/ls-server/latest/docs/General%20Concepts.pdf
- https://lightstreamer.com/blog/lightstreamer-helm-chart-deploy-real-time-streaming-on-kubernetes/
- https://github.com/Lightstreamer/helm-charts
- https://demos.lightstreamer.com/MonitorDemo/
- https://lightstreamer.com/products/lightstreamer/
- http://pushdev5.telecomdigital.cc/dashboard/
- https://push.lightstreamer.com/
- https://lightstreamer.com/
