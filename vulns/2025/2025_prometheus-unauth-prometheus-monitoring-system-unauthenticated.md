---
title: 'prometheus-unauth: Prometheus Monitoring System - Unauthenticated'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Prometheus Monitoring System
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/prometheus/prometheus-unauth.yaml
biupoc_url: https://poc.biu.life/ti/OHZFXevfwi_XLLzgqXwkaTwFZa-T-m8B7mqOQpwhCKeNKB61niVVYrhrAVuIB0AuluFkbpux6mIxdYmacDEoOomDbLV5jsswWUJxIOUxPg
references:
- https://pentest-tools.com/vulnerabilities-exploits/prometheus-monitoring-system-unauthenticated_26952
- https://s4e.io/tools/prometheus-monitoring-system-unauthenticated-access-detection-scanner
- https://prometheus.io/docs/operating/security/
- https://www.acunetix.com/vulnerabilities/web/unrestricted-access-to-prometheus-metrics/
- https://www.aquasec.com/blog/300000-prometheus-servers-and-exporters-exposed-to-dos-attacks/
- https://thehackernews.com/2024/12/296000-prometheus-instances-exposed.html
- https://s4e.io/tools/prometheus-unauth-config-api-endpoint-vulnerability-scanner
- https://oneuptime.com/blog/post/2026-01-25-secure-prometheus/view
- https://www.robustperception.io/prometheus-security-authentication-authorization-and-encryption
- https://medium.com/@Rahul.Masal/how-i-found-an-exposed-prometheus-metrics-endpoint-and-earned-5-000-in-bug-bounty-f2f72a5766c2
---

# prometheus-unauth: Prometheus Monitoring System - Unauthenticated

> 数据来源：[BiuPoC](https://poc.biu.life/ti/OHZFXevfwi_XLLzgqXwkaTwFZa-T-m8B7mqOQpwhCKeNKB61niVVYrhrAVuIB0AuluFkbpux6mIxdYmacDEoOomDbLV5jsswWUJxIOUxPg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Prometheus Monitoring System
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Detects unauthenticated access to Prometheus Time Series Collection and Processing Server by checking for specific elements in the response from the `/graph` endpoint.

## PoC

```yaml
id: prometheus-unauth

info:
  name: Prometheus Monitoring System - Unauthenticated
  author: pussycat0x
  severity: high
  description: |
    Detects unauthenticated access to Prometheus Time Series Collection and Processing Server by checking for specific elements in the response from the `/graph` endpoint.
  metadata:
    verified: true
    max-request: 2
    shodan-query: http.title:"Prometheus Time Series"
  tags: unauth,prometheus,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/config"
      - "{{BaseURL}}/api/v1/status/config"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "global:"
          - "scrape_configs:"
          - "scrape_interval"
        condition: and

      - type: status
        status:
          - 200
# digest: 4a0a00473045022034e04fe6dafe2bdfb3605a6ad2841a70e519d290bb3a35bfeffa4ac940b4e930022100a427e0d7f91a157ec6849d5e94ecdf36f4aeb6f212bf72c66b91573eee1bd924:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_prometheus-unauth-prometheus-monitoring-system-unauthenticated.yaml`](../../pocs/2025/2025_prometheus-unauth-prometheus-monitoring-system-unauthenticated.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/prometheus/prometheus-unauth.yaml
- https://pentest-tools.com/vulnerabilities-exploits/prometheus-monitoring-system-unauthenticated_26952
- https://s4e.io/tools/prometheus-monitoring-system-unauthenticated-access-detection-scanner
- https://prometheus.io/docs/operating/security/
- https://www.acunetix.com/vulnerabilities/web/unrestricted-access-to-prometheus-metrics/
- https://www.aquasec.com/blog/300000-prometheus-servers-and-exporters-exposed-to-dos-attacks/
- https://thehackernews.com/2024/12/296000-prometheus-instances-exposed.html
- https://s4e.io/tools/prometheus-unauth-config-api-endpoint-vulnerability-scanner
- https://oneuptime.com/blog/post/2026-01-25-secure-prometheus/view
- https://www.robustperception.io/prometheus-security-authentication-authorization-and-encryption
- https://medium.com/@Rahul.Masal/how-i-found-an-exposed-prometheus-metrics-endpoint-and-earned-5-000-in-bug-bounty-f2f72a5766c2
