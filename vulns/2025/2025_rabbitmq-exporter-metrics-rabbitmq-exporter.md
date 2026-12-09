---
title: 'rabbitmq-exporter-metrics: RabbitMQ Exporter'
cve: ''
severity: 低危
type: ''
vendor: vmware
product: RabbitMQ Exporter
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/rabbitmq-exporter-metrics.yaml
biupoc_url: https://poc.biu.life/ti/Eqo3O1yEjFFSHR5wlPXWvfWoH4jPdXTyXPVMRssxJPIT5AAEKa7rkXbc9lXFMqEuGKDTe1nF7nOfaCE
references:
- https://github.com/kbudde/rabbitmq_exporter
- https://www.rabbitmq.com/docs/prometheus
- https://artifacthub.io/packages/helm/prometheus-community/prometheus-rabbitmq-exporter
- https://grafana.com/grafana/dashboards/10120-rabbitmq-metrics/
- https://github.com/rabbitmq/rabbitmq-server/blob/master/deps/rabbitmq_prometheus/README.md
- https://hub.docker.com/r/kbudde/rabbitmq-exporter
- https://claiobserver.claion.io/rabbitmq-exporter-review/
- https://www.rabbitmq.com/docs/monitoring
- https://grafana.com/docs/grafana-cloud/knowledge-graph/advanced-configuration/enable-prom-metrics-collection/messaging-frameworks/rabbitmq/
- https://medium.com/@jimoh_abdol/building-a-custom-rabbitmq-exporter-for-better-queue-monitoring-53fb0493a634
---

# rabbitmq-exporter-metrics: RabbitMQ Exporter

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Eqo3O1yEjFFSHR5wlPXWvfWoH4jPdXTyXPVMRssxJPIT5AAEKa7rkXbc9lXFMqEuGKDTe1nF7nOfaCE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：RabbitMQ Exporter
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

RabbitMQ Exporter is exposed.

## PoC

```yaml
id: rabbitmq-exporter-metrics

info:
  name: RabbitMQ Exporter
  author: DhiyaneshDk
  severity: low
  description: RabbitMQ Exporter is exposed.
  classification:
    cpe: cpe:2.3:a:vmware:rabbitmq:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: vmware
    product: rabbitmq
    shodan-query: title:"RabbitMQ Exporter"
  tags: rabbitmq,exposure,debug,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/metrics"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "rabbitmq_up"
          - "rabbitmq_exporter_build_info"
        condition: and

      - type: status
        status:
          - 200
# digest: 4b0a00483046022100c0503910628b7800de5e8aea02311e68906d80a590494537c8038df1be5d4ebe022100aa2c6ba93fdbef5dd1ffd63856d9b43a219be58421a8a2b8cf03cec54f689b33:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_rabbitmq-exporter-metrics-rabbitmq-exporter.yaml`](../../pocs/2025/2025_rabbitmq-exporter-metrics-rabbitmq-exporter.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/rabbitmq-exporter-metrics.yaml
- https://github.com/kbudde/rabbitmq_exporter
- https://www.rabbitmq.com/docs/prometheus
- https://artifacthub.io/packages/helm/prometheus-community/prometheus-rabbitmq-exporter
- https://grafana.com/grafana/dashboards/10120-rabbitmq-metrics/
- https://github.com/rabbitmq/rabbitmq-server/blob/master/deps/rabbitmq_prometheus/README.md
- https://hub.docker.com/r/kbudde/rabbitmq-exporter
- https://claiobserver.claion.io/rabbitmq-exporter-review/
- https://www.rabbitmq.com/docs/monitoring
- https://grafana.com/docs/grafana-cloud/knowledge-graph/advanced-configuration/enable-prom-metrics-collection/messaging-frameworks/rabbitmq/
- https://medium.com/@jimoh_abdol/building-a-custom-rabbitmq-exporter-for-better-queue-monitoring-53fb0493a634
