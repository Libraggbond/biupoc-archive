---
title: 'prometheus-promtail: Prometheus Promtail - Exposure'
cve: ''
severity: 中危
type: ''
vendor: ''
product: prometheus promtail
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/prometheus-promtail.yaml
biupoc_url: https://poc.biu.life/ti/N4dqahAF_OlHXcxXmFUXW9KSQul5cTzauieGlYfFbxKYaOjvzASFUEH3J2bsevZAxISsITBsQA_tCCRWBQ
references:
- https://www.scribd.com/document/750003702/nykaa
- https://grafana.com/docs/loki/latest/send-data/promtail/
- https://github.com/grafana/loki/issues/8680
- https://thehackernews.com/2024/12/296000-prometheus-instances-exposed.html
- https://app.opencve.io/cve/?vendor=prometheus
- https://nvd.nist.gov/vuln/detail/CVE-2024-52307
---

# prometheus-promtail: Prometheus Promtail - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/N4dqahAF_OlHXcxXmFUXW9KSQul5cTzauieGlYfFbxKYaOjvzASFUEH3J2bsevZAxISsITBsQA_tCCRWBQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：prometheus promtail
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Prometheus Promtail is an agent that gathers log data from various sources, such as files or systemd journal.

## PoC

```yaml
id: prometheus-promtail

info:
  name: Prometheus Promtail - Exposure
  author: irshad ahamed
  severity: medium
  description: |
    Prometheus Promtail is an agent that gathers log data from various sources, such as files or systemd journal.
  reference:
    - https://grafana.com/docs/loki/latest/clients/promtail/
    - https://github.com/grafana/loki/issues/8680
  metadata:
    verified: true
    max-request: 1
    shodan-query: http.favicon.hash:932345713
  tags: misconfig,prometheus,promtail,exposure,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/service-discovery"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - '>Promtail</a>'
          - 'https://github.com/grafana/loki'
        condition: and

      - type: status
        status:
          - 200
# digest: 490a004630440220722d378a86e281a58b818deb02a97340ecef0cab2e765fecd6776e58f0594c4c02207e1c7bee6e6521e2cbd9bba65b4b72ae172164b0313c0502591c1ba75c21d19a:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_prometheus-promtail-prometheus-promtail-exposure.yaml`](../../pocs/2025/2025_prometheus-promtail-prometheus-promtail-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/prometheus-promtail.yaml
- https://www.scribd.com/document/750003702/nykaa
- https://grafana.com/docs/loki/latest/send-data/promtail/
- https://github.com/grafana/loki/issues/8680
- https://thehackernews.com/2024/12/296000-prometheus-instances-exposed.html
- https://app.opencve.io/cve/?vendor=prometheus
- https://nvd.nist.gov/vuln/detail/CVE-2024-52307
