---
title: 'apache-skywalking-dashboard: Apache SkyWalking - Dashboard'
cve: ''
severity: 高危
type: ''
vendor: apache
product: apache skywalking dashboard
published: '2026-05-09'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/apache/apache-skywalking-dashboard.yaml
biupoc_url: https://poc.biu.life/ti/7wnS6JCAkKiqbDQB9hrC7AkUEyE34allDhAIz40tUCsO4PmB8k0ZnN5zhXGLECsaGbydWJ-8V7sr44_BPdHChIcooOU
references:
- https://skywalking.apache.org/
- https://skywalking.apache.org/docs/main/next/en/ui/readme/
- https://skywalking.apache.org/docs/skywalking-banyandb/next/interacting/web-ui/dashboard/
- https://github.com/apache/skywalking
- https://grafana.com/grafana/plugins/apache-skywalking-datasource/
- https://skywalking.apache.org/blog/2023-03-17-build-grafana-dashboards-for-apache-skywalking-native-promql-support/
- https://skywalking.apache.org/docs/main/next/en/setup/backend/dashboards-so11y-satellite/
- https://skywalking.apache.org/docs/main/v9.4.0/en/ui/readme/
- https://demo.skywalking.apache.org/
- https://skywalking.apache.org/docs/main/next/en/setup/backend/ui-grafana/
---

# apache-skywalking-dashboard: Apache SkyWalking - Dashboard

> 数据来源：[BiuPoC](https://poc.biu.life/ti/7wnS6JCAkKiqbDQB9hrC7AkUEyE34allDhAIz40tUCsO4PmB8k0ZnN5zhXGLECsaGbydWJ-8V7sr44_BPdHChIcooOU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：apache skywalking dashboard
- **收录日期**：2026-05-09
- **PoC 状态**：Public

## 描述

Apache SkyWalking server, an APM, Application Performance Monitoring System, exposed the backend monitoring dashboard. An attacker can execute unauthorized operations.

## PoC

```yaml
id: apache-skywalking-dashboard

info:
  name: Apache SkyWalking - Dashboard
  author: icarot
  severity: high
  description: |
    Apache SkyWalking server, an APM, Application Performance Monitoring System, exposed the backend monitoring dashboard. An attacker can execute unauthorized operations.
  reference:
    - https://github.com/apache/skywalking
    - https://github.com/apache/skywalking-ui
  metadata:
    max-request: 9
    vendor: apache
    product: skywalking
    shodan-query: title:"Apache SkyWalking"
  tags: apache,skywalking,misconfig,exposure

http:
  - raw:
      - |
        GET /dashboard/list HTTP/1.1
        Host: {{Hostname}}

    matchers-condition: and
    matchers:
      - type: word
        words:
          - 'title>Apache SkyWalking'
          - '/css/monaco-editor'
        condition: and

      - type: status
        status:
          - 200
# digest: 4a0a0047304502203c55f2b5abf5d4f94affcc99c6e821867a58a2d01a521611aed3efa00782d8cc0221008ae05ea0ee3ccd20a891155f7da981e4bcfb82c34a6d11d257323da01bac2e89:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_apache-skywalking-dashboard-apache-skywalking-dashboard.yaml`](../../pocs/2026/2026_apache-skywalking-dashboard-apache-skywalking-dashboard.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/apache/apache-skywalking-dashboard.yaml
- https://skywalking.apache.org/
- https://skywalking.apache.org/docs/main/next/en/ui/readme/
- https://skywalking.apache.org/docs/skywalking-banyandb/next/interacting/web-ui/dashboard/
- https://github.com/apache/skywalking
- https://grafana.com/grafana/plugins/apache-skywalking-datasource/
- https://skywalking.apache.org/blog/2023-03-17-build-grafana-dashboards-for-apache-skywalking-native-promql-support/
- https://skywalking.apache.org/docs/main/next/en/setup/backend/dashboards-so11y-satellite/
- https://skywalking.apache.org/docs/main/v9.4.0/en/ui/readme/
- https://demo.skywalking.apache.org/
- https://skywalking.apache.org/docs/main/next/en/setup/backend/ui-grafana/
