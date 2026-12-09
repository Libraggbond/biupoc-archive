---
title: 'postgres-exporter-metrics: Postgres Exporter Metrics'
cve: ''
severity: 低危
type: ''
vendor: ''
product: Postgres Exporter Metrics
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/postgres-exporter-metrics.yaml
biupoc_url: https://poc.biu.life/ti/Bl3h4-C6BwmBrMJiDRuFxTp7ZELPKTrJVaqcTTyaITlc90bIhP-Wi3emzrdZYs4uPQLOMxYXMu32xjZDjQ
references:
- https://github.com/prometheus-community/postgres_exporter
- https://grafana.com/oss/prometheus/exporters/postgres-exporter/
- https://github.com/pgsty/pg_exporter
- https://www.sysdig.com/blog/postgresql-monitoring
- https://artifacthub.io/packages/helm/prometheus-community/prometheus-postgres-exporter
- https://www.ongres.com/blog/create-prometheus-integrated-postgres-custom-metrics/
- https://stackgres.io/doc/0.9/monitoring/metrics/postgres_exporter
- https://www.postgresql.org/about/news/pg_exporter-v100-released-next-level-pg-observability-3073/
- https://docs.gitlab.com/administration/monitoring/prometheus/postgres_exporter/
- https://hub.docker.com/r/bitnami/postgres-exporter
---

# postgres-exporter-metrics: Postgres Exporter Metrics

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Bl3h4-C6BwmBrMJiDRuFxTp7ZELPKTrJVaqcTTyaITlc90bIhP-Wi3emzrdZYs4uPQLOMxYXMu32xjZDjQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Postgres Exporter Metrics
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Postgres Exporter Metrics is exposed.

## PoC

```yaml
id: postgres-exporter-metrics

info:
  name: Postgres Exporter Metrics
  author: DhiyaneshDk
  severity: low
  description: Postgres Exporter Metrics is exposed.
  metadata:
    verified: true
    max-request: 1
    shodan-query: title:"Postgres exporter"
  tags: postgres,exposure,debug,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/metrics"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "postgres"
          - "# HELP"
        condition: and

      - type: status
        status:
          - 200
# digest: 4b0a00483046022100e920e491262407362e07701eebc3a606c58f0696c43ad4210e6167efe056a647022100d2d50d9fa771827e82a807c95c07f78ddfaf33b7937f80039d78a7ddda0bf412:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_postgres-exporter-metrics-postgres-exporter-metrics.yaml`](../../pocs/2025/2025_postgres-exporter-metrics-postgres-exporter-metrics.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/postgres-exporter-metrics.yaml
- https://github.com/prometheus-community/postgres_exporter
- https://grafana.com/oss/prometheus/exporters/postgres-exporter/
- https://github.com/pgsty/pg_exporter
- https://www.sysdig.com/blog/postgresql-monitoring
- https://artifacthub.io/packages/helm/prometheus-community/prometheus-postgres-exporter
- https://www.ongres.com/blog/create-prometheus-integrated-postgres-custom-metrics/
- https://stackgres.io/doc/0.9/monitoring/metrics/postgres_exporter
- https://www.postgresql.org/about/news/pg_exporter-v100-released-next-level-pg-observability-3073/
- https://docs.gitlab.com/administration/monitoring/prometheus/postgres_exporter/
- https://hub.docker.com/r/bitnami/postgres-exporter
