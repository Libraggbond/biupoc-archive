---
title: 'mongodb-exporter-metrics: MongoDB Exporter - Detect'
cve: ''
severity: 中危
type: ''
vendor: ''
product: MongoDB Exporter
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/mongodb-exporter-metrics.yaml
biupoc_url: https://poc.biu.life/ti/U-tKY1rRqVMWrrJa8HmjJ-AdJi4VG0-LJsOUFuPBQUJ7TASOzwa5QKqBICy1iikWrRMGRg8I4gU2oo6pdTHgLn9PnA
references:
- https://github.com/percona/mongodb_exporter
- https://grafana.com/docs/grafana-cloud/knowledge-graph/advanced-configuration/enable-prom-metrics-collection/data-stores/mongodb/
- https://sumanta9090.medium.com/monitoring-mongodb-with-prometheus-using-the-mongodb-exporter-3a5625865f25
- https://logz.io/blog/mongodb-monitoring-prometheus-best-practices/
- https://forums.percona.com/t/how-to-use-mongodb-exporter-metrics-in-grafana/10175
- https://hub.docker.com/r/percona/mongodb_exporter
- https://www.digitalocean.com/community/tutorials/how-to-monitor-mongodb-with-grafana-and-prometheus-on-ubuntu-20-04
---

# mongodb-exporter-metrics: MongoDB Exporter - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/U-tKY1rRqVMWrrJa8HmjJ-AdJi4VG0-LJsOUFuPBQUJ7TASOzwa5QKqBICy1iikWrRMGRg8I4gU2oo6pdTHgLn9PnA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：MongoDB Exporter
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

MongoDB exporter was detected.

## PoC

```yaml
id: mongodb-exporter-metrics

info:
  name: MongoDB Exporter - Detect
  author: pussycat0x
  severity: medium
  description: MongoDB exporter was detected.
  reference:
    - https://github.com/percona/mongodb_exporter
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N
    cvss-score: 5.3
    cwe-id: CWE-200
  metadata:
    verified: true
    max-request: 1
    shodan-query: title:"MongoDB exporter"
  tags: mongodb,exposure,debug,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/metrics"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "# HELP"

      - type: word
        part: body
        words:
          - "mongodb"
          - "mongodb_exporter_build_info"
        condition: or

      - type: status
        status:
          - 200
# digest: 4a0a00473045022051492e5b7bfd91203922acd3deded4db33788713b99761c9df1e6f0159afcea6022100ff8ec3c324278f90b4815222e4d0aee3405d43ea746498c1ef0a21911a4a2e6a:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_mongodb-exporter-metrics-mongodb-exporter-detect.yaml`](../../pocs/2025/2025_mongodb-exporter-metrics-mongodb-exporter-detect.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/mongodb-exporter-metrics.yaml
- https://github.com/percona/mongodb_exporter
- https://grafana.com/docs/grafana-cloud/knowledge-graph/advanced-configuration/enable-prom-metrics-collection/data-stores/mongodb/
- https://sumanta9090.medium.com/monitoring-mongodb-with-prometheus-using-the-mongodb-exporter-3a5625865f25
- https://logz.io/blog/mongodb-monitoring-prometheus-best-practices/
- https://forums.percona.com/t/how-to-use-mongodb-exporter-metrics-in-grafana/10175
- https://hub.docker.com/r/percona/mongodb_exporter
- https://www.digitalocean.com/community/tutorials/how-to-monitor-mongodb-with-grafana-and-prometheus-on-ubuntu-20-04
