---
title: 'haproxy-exporter-metrics: Detect Haproxy Exporter'
cve: ''
severity: 低危
type: ''
vendor: haproxy
product: haproxy-exporter-metrics
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/haproxy-exporter-metrics.yaml
biupoc_url: https://poc.biu.life/ti/NM6tB0tZ8ocoIuLQ2HdhDU1wq5pZnt4U9d_N2cN6Ji3HzdfoSeSOONxGhPXD2q0ZDH2YGd5LKdzZKylxe4-6fA
references:
- https://www.scribd.com/document/750003702/nykaa
- https://github.com/prometheus/haproxy_exporter
- https://www.haproxy.com/blog/haproxy-exposes-a-prometheus-metrics-endpoint
- https://www.haproxy.com/documentation/haproxy-configuration-tutorials/alerts-and-monitoring/prometheus/
- https://oneuptime.com/blog/post/2026-03-20-haproxy-prometheus-grafana-ipv4/view
- https://ellie.wtf/notes/haproxy-prometheus-metrics/
---

# haproxy-exporter-metrics: Detect Haproxy Exporter

> 数据来源：[BiuPoC](https://poc.biu.life/ti/NM6tB0tZ8ocoIuLQ2HdhDU1wq5pZnt4U9d_N2cN6Ji3HzdfoSeSOONxGhPXD2q0ZDH2YGd5LKdzZKylxe4-6fA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：haproxy-exporter-metrics
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Haproxy metrics is exposed.

## PoC

```yaml
id: haproxy-exporter-metrics

info:
  name: Detect Haproxy Exporter
  author: pussycat0x
  severity: low
  description: Haproxy metrics is exposed.
  classification:
    cpe: cpe:2.3:a:haproxy:haproxy:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: haproxy
    product: haproxy
    shodan-query: title:"haproxy exporter"
  tags: haproxy,exposure,debug,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/metrics"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "HELP haproxy_"

      - type: word
        part: body
        words:
          - "haproxy_exporter"
          - "haproxy_backend"
        condition: or

      - type: status
        status:
          - 200
# digest: 490a00463044022053c2adba10bbb1aa080452aa948c0772c9278d08802bc08b8fcea4b703b2b8cd022009f26836cb438dea23e436c44f0e548c9d17966dd0dfe4c2cff17dc8b338c174:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_haproxy-exporter-metrics-detect-haproxy-exporter.yaml`](../../pocs/2025/2025_haproxy-exporter-metrics-detect-haproxy-exporter.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/haproxy-exporter-metrics.yaml
- https://www.scribd.com/document/750003702/nykaa
- https://github.com/prometheus/haproxy_exporter
- https://www.haproxy.com/blog/haproxy-exposes-a-prometheus-metrics-endpoint
- https://www.haproxy.com/documentation/haproxy-configuration-tutorials/alerts-and-monitoring/prometheus/
- https://oneuptime.com/blog/post/2026-03-20-haproxy-prometheus-grafana-ipv4/view
- https://ellie.wtf/notes/haproxy-prometheus-metrics/
