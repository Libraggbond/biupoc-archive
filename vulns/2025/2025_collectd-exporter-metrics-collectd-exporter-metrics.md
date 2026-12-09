---
title: 'collectd-exporter-metrics: Collectd Exporter Metrics'
cve: ''
severity: 低危
type: ''
vendor: ''
product: collectd-exporter-metrics
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/collectd-exporter-metrics.yaml
biupoc_url: https://poc.biu.life/ti/QXe9y-JJg8lwNxJLTU27DNieuh35HtDLO-G8E76oWbNAf7aKcX7E6L7KxlTHmMxdLTR8fm57yoP9ib8REQ
references:
- https://github.com/prometheus/collectd_exporter
- https://aws.amazon.com/blogs/mt/viewing-collectd-statistics-with-amazon-managed-service-for-prometheus-and-amazon-managed-service-for-grafana/
- https://docs.apica.io/integrations/list-of-integrations/prometheus/prometheus-collectd-exporter
- https://learn.netdata.cloud/docs/collecting-metrics/collectors/applications/collectd
- https://www.linuxjournal.com/content/linux-system-monitoring-prometheus-grafana-and-collectd
- https://prometheus.io/docs/instrumenting/exporters/
- http://collectd.org/
- https://s4e.io/tools/collectd-exporter-metrics-exposure-scanner
---

# collectd-exporter-metrics: Collectd Exporter Metrics

> 数据来源：[BiuPoC](https://poc.biu.life/ti/QXe9y-JJg8lwNxJLTU27DNieuh35HtDLO-G8E76oWbNAf7aKcX7E6L7KxlTHmMxdLTR8fm57yoP9ib8REQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：collectd-exporter-metrics
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Collectd Exporter Metrics is exposed.

## PoC

```yaml
id: collectd-exporter-metrics

info:
  name: Collectd Exporter Metrics
  author: DhiyaneshDk
  severity: low
  description: Collectd Exporter Metrics is exposed.
  metadata:
    verified: true
    max-request: 1
    shodan-query: title:"Collectd Exporter"
  tags: collectd,exposure,debug,misconfig,vuln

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
          - "collectd_"
        condition: and

      - type: status
        status:
          - 200
# digest: 4b0a00483046022100fde6cdb177622e4c1cf0e91f6f1a2054b398269bff6650a3a8809823123c2926022100c3c841dd471e1f63cc708ba7b5da0de586169765c416a8a407c2d175adfccc6f:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_collectd-exporter-metrics-collectd-exporter-metrics.yaml`](../../pocs/2025/2025_collectd-exporter-metrics-collectd-exporter-metrics.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/collectd-exporter-metrics.yaml
- https://github.com/prometheus/collectd_exporter
- https://aws.amazon.com/blogs/mt/viewing-collectd-statistics-with-amazon-managed-service-for-prometheus-and-amazon-managed-service-for-grafana/
- https://docs.apica.io/integrations/list-of-integrations/prometheus/prometheus-collectd-exporter
- https://learn.netdata.cloud/docs/collecting-metrics/collectors/applications/collectd
- https://www.linuxjournal.com/content/linux-system-monitoring-prometheus-grafana-and-collectd
- https://prometheus.io/docs/instrumenting/exporters/
- http://collectd.org/
- https://s4e.io/tools/collectd-exporter-metrics-exposure-scanner
