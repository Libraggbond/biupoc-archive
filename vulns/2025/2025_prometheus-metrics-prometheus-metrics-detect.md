---
title: 'prometheus-metrics: Prometheus Metrics - Detect'
cve: ''
severity: 中危
type: ''
vendor: ''
product: prometheusmetrics
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/prometheus-metrics.yaml
biupoc_url: https://poc.biu.life/ti/Y8tnGsXhP0PPF5x6E3YTaLObBtNRcq_EDlzLDUmnaYYXpKw9fxySHklBEvXJ9PMMns_wo5p38KLPoA
references:
- https://www.scribd.com/document/750003702/nykaa
- https://prometheus.io/docs/concepts/metric_types/
- https://www.tigera.io/learn/guides/prometheus-monitoring/prometheus-metrics/
- https://prometheus.io/
- https://logz.io/learn/prometheus-metrics-guide/
- https://last9.io/blog/prometheus-metrics-types-a-deep-dive/
- https://stackify.com/an-introductory-guide-to-prometheus-metrics/
---

# prometheus-metrics: Prometheus Metrics - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Y8tnGsXhP0PPF5x6E3YTaLObBtNRcq_EDlzLDUmnaYYXpKw9fxySHklBEvXJ9PMMns_wo5p38KLPoA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：prometheusmetrics
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Prometheus metrics page was detected.

## PoC

```yaml
id: prometheus-metrics

info:
  name: Prometheus Metrics - Detect
  author: dhiyaneshDK,philippedelteil
  severity: medium
  description: Prometheus metrics page was detected.
  reference:
    - https://github.com/prometheus/prometheus
    - https://hackerone.com/reports/1026196
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N
    cvss-score: 5.3
    cwe-id: CWE-200
  metadata:
    max-request: 2
  tags: exposure,prometheus,hackerone,config,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/metrics"
      - "{{BaseURL}}/api/metrics"

    stop-at-first-match: true

    matchers-condition: and
    matchers:
      - type: word
        words:
          - 'cpu_seconds_total'
          - 'http_request_duration_seconds'
          - 'process_virtual_memory_bytes'
          - 'process_start_time_seconds'
        condition: or

      - type: word
        part: body
        words:
          - "lvm_"
          - "kube"
          - "namedprocess"
          - "mysqld"
          - "collectd_"
          - "libvirt_"
          - "mongodb"
          - "blackbox_"
          - "haproxy_"
          - "rabbitmq_"
        negative: true

      - type: status
        status:
          - 200
# digest: 490a00463044022045c7abdb0dbdcd2cff714e5b9586455be3d0dff18eefe17d939a3be39f8e70d702202020de98f1f94163e12416dd96224bf7112036e3a473d85b582ec8c4ff2c3241:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_prometheus-metrics-prometheus-metrics-detect.yaml`](../../pocs/2025/2025_prometheus-metrics-prometheus-metrics-detect.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/configs/prometheus-metrics.yaml
- https://www.scribd.com/document/750003702/nykaa
- https://prometheus.io/docs/concepts/metric_types/
- https://www.tigera.io/learn/guides/prometheus-monitoring/prometheus-metrics/
- https://prometheus.io/
- https://logz.io/learn/prometheus-metrics-guide/
- https://last9.io/blog/prometheus-metrics-types-a-deep-dive/
- https://stackify.com/an-introductory-guide-to-prometheus-metrics/
