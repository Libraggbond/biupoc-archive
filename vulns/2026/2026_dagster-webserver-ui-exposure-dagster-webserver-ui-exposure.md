---
title: 'dagster-webserver-ui-exposure: Dagster - Webserver UI Exposure'
cve: ''
severity: 中危
type: ''
vendor: ''
product: dagster
published: '2026-01-16'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposed-panels/dagster-webserver-ui-exposure.yaml
biupoc_url: https://poc.biu.life/ti/_ShCoo4bvU4m35p0usAKutzVzsVz2qKxaQBEJgJKX_WkJtQC81v5c1l8Xfqib2h3tDZwVHtU0BQgCsOO1zc1B8I3tGet
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposed-panels/dagster-webserver-ui-exposure.yaml
- https://pentest-tools.com/vulnerabilities-exploits/dagster-webserver-ui-exposure_28606
- https://docs.dagster.io/guides/operate/webserver
- https://s4e.io/tools/dagster-webserver-ui-exposure-detection-scanner
- https://github.com/projectdiscovery/nuclei-templates/releases
- https://cve.imfht.com/poc_detail/21acda137815068c26d1f996c8e37878f9f6c31b
- https://docs.dagster.io/deployment/oss/deployment-options/deploying-dagster-as-a-service
- https://docs.dagster.io/deployment/oss/oss-deployment-architecture
---

# dagster-webserver-ui-exposure: Dagster - Webserver UI Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/_ShCoo4bvU4m35p0usAKutzVzsVz2qKxaQBEJgJKX_WkJtQC81v5c1l8Xfqib2h3tDZwVHtU0BQgCsOO1zc1B8I3tGet) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：dagster
- **收录日期**：2026-01-16
- **PoC 状态**：Public

## 描述

Detected an exposed Dagster data orchestration webserver UI, potentially allowing unauthorized access to data pipelines, job configurations, and execution history.

## PoC

```yaml
id: dagster-webserver-ui-exposure

info:
  name: Dagster - Webserver UI Exposure
  author: 0x_Akoko
  severity: medium
  description: |
    Detected an exposed Dagster data orchestration webserver UI, potentially allowing unauthorized access to data pipelines, job configurations, and execution history.
  reference:
    - https://dagster.io/
    - https://github.com/dagster-io/dagster
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:L/A:N
    cvss-score: 6.5
    cwe-id: CWE-200
  metadata:
    verified: true
    max-request: 1
    shodan-query: http.title:"Dagster"
    fofa-query: title="Dagster"
  tags: dagster,data,exposure,panel,discovery

http:
  - method: GET
    path:
      - "{{BaseURL}}/"

    host-redirects: true
    max-redirects: 2

    matchers:
      - type: dsl
        dsl:
          - 'status_code == 200'
          - 'contains_all(body, "Dagster</title>", "initialization-data", "instanceId")'
          - 'contains_any(body, "liveDataPollRate", "telemetryEnabled", "pathPrefix") || contains(header, "X-Dagster")'
        condition: and
# digest: 4a0a00473045022100ac8d09c0ecdab77ae4e66e78ce4eb2d2bd55f471e251d78db24223492f36502d02204915f3a20d40e557b497238f43081c987535fa0649c627aa1c290e5e98de23eb:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_dagster-webserver-ui-exposure-dagster-webserver-ui-exposure.yaml`](../../pocs/2026/2026_dagster-webserver-ui-exposure-dagster-webserver-ui-exposure.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposed-panels/dagster-webserver-ui-exposure.yaml
- https://pentest-tools.com/vulnerabilities-exploits/dagster-webserver-ui-exposure_28606
- https://docs.dagster.io/guides/operate/webserver
- https://s4e.io/tools/dagster-webserver-ui-exposure-detection-scanner
- https://github.com/projectdiscovery/nuclei-templates/releases
- https://cve.imfht.com/poc_detail/21acda137815068c26d1f996c8e37878f9f6c31b
- https://docs.dagster.io/deployment/oss/deployment-options/deploying-dagster-as-a-service
- https://docs.dagster.io/deployment/oss/oss-deployment-architecture
