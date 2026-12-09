---
title: 'redis-exporter-metrics: Redis Exporter Metrics - Exposure'
cve: ''
severity: 低危
type: ''
vendor: redis
product: Redis Exporter Metrics
published: '2026-05-09'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/redis-exporter-metrics.yaml
biupoc_url: https://poc.biu.life/ti/HBVT4EnfmryVauPY7uc0l8isooityDUMWH_emp9p4ZMwC4Euq2PR_0VjvNbcc7dkgNfqNeovJvfybjGwjDy2MPqH
references:
- https://github.com/oliver006/redis_exporter
- https://grafana.com/oss/prometheus/exporters/redis-exporter/
- https://s4e.io/tools/redis-exporter-metrics-exposure-3797
- https://pentest-tools.com/vulnerabilities-exploits/redis-exporter-metrics-exposure_29280
- https://artifacthub.io/packages/helm/prometheus-community/prometheus-redis-exporter
- https://oneuptime.com/blog/post/2026-03-31-redis-how-to-set-up-redis-exporter-for-prometheus/view
- https://claiobserver.claion.io/redis-exporter-review/
- https://medium.com/the-metricfire-blog/how-to-monitor-redis-performance-819125702401
- https://www.sysdig.com/blog/redis-prometheus
- https://logz.io/blog/how-to-monitor-redis-with-prometheus/
---

# redis-exporter-metrics: Redis Exporter Metrics - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/HBVT4EnfmryVauPY7uc0l8isooityDUMWH_emp9p4ZMwC4Euq2PR_0VjvNbcc7dkgNfqNeovJvfybjGwjDy2MPqH) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Redis Exporter Metrics
- **收录日期**：2026-05-09
- **PoC 状态**：Public

## 描述

Redis Exporter metrics endpoint is exposed.

## PoC

```yaml
id: redis-exporter-metrics

info:
  name: Redis Exporter Metrics - Exposure
  author: koungq
  severity: low
  description: Redis Exporter metrics endpoint is exposed.
  reference:
    - https://github.com/oliver006/redis_exporter
  classification:
    cvss-metrics: CVSS:3.0/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N
    cvss-score: 5.3
    cwe-id: CWE-200
  metadata:
    verified: true
    max-request: 1
  tags: redis,exporter,metrics,exposure,misconfig

http:
  - method: GET
    path:
      - "{{BaseURL}}/metrics"

    matchers:
      - type: dsl
        dsl:
          - 'contains_any(body, "redis_connected_clients", "redis_memory_used_bytes", "redis_instance_info")'
          - 'contains_all(body, "# HELP", "redis_exporter_build_info", "redis_up")'
          - 'contains(content_type, "text/plain")'
          - 'status_code == 200'
        condition: and
# digest: 490a0046304402201135687665d51ddf28b5fcf57259dfb8017daa2d1c0da2593dbd770e3aa2bf09022035b8856a2a7a0b431438cb53583f372d35afc45d724692f70a0158f1938bc990:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_redis-exporter-metrics-redis-exporter-metrics-exposure.yaml`](../../pocs/2026/2026_redis-exporter-metrics-redis-exporter-metrics-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/redis-exporter-metrics.yaml
- https://github.com/oliver006/redis_exporter
- https://grafana.com/oss/prometheus/exporters/redis-exporter/
- https://s4e.io/tools/redis-exporter-metrics-exposure-3797
- https://pentest-tools.com/vulnerabilities-exploits/redis-exporter-metrics-exposure_29280
- https://artifacthub.io/packages/helm/prometheus-community/prometheus-redis-exporter
- https://oneuptime.com/blog/post/2026-03-31-redis-how-to-set-up-redis-exporter-for-prometheus/view
- https://claiobserver.claion.io/redis-exporter-review/
- https://medium.com/the-metricfire-blog/how-to-monitor-redis-performance-819125702401
- https://www.sysdig.com/blog/redis-prometheus
- https://logz.io/blog/how-to-monitor-redis-with-prometheus/
