---
title: 'prometheus-log: Exposed Prometheus'
cve: ''
severity: 低危
type: ''
vendor: prometheus
product: prometheus
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/prometheus/prometheus-log.yaml
biupoc_url: https://poc.biu.life/ti/qIhg-7_Kcj5l_iHSO07ZKKrUy2NKOI2lKnYCaQGaXSTsRX1Iup73AikgnX8bzu8ZjkhF
references:
- https://www.sysdig.com/blog/exposed-prometheus-exploit-kubernetes-kubeconeu
- https://hackerone.com/reports/1200583
- https://www.acunetix.com/vulnerabilities/web/unrestricted-access-to-prometheus-metrics/
- https://jfrog.com/blog/dont-let-prometheus-steal-your-fire/
- https://www.aquasec.com/blog/300000-prometheus-servers-and-exporters-exposed-to-dos-attacks/
- https://prometheus.io/docs/operating/security/
- https://www.akto.io/test/exposed-prometheus-metrics
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/prometheus-log.yaml
---

# prometheus-log: Exposed Prometheus

> 数据来源：[BiuPoC](https://poc.biu.life/ti/qIhg-7_Kcj5l_iHSO07ZKKrUy2NKOI2lKnYCaQGaXSTsRX1Iup73AikgnX8bzu8ZjkhF) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：prometheus
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Prometheus instance is exposed.

## PoC

```yaml
id: prometheus-log

info:
  name: Exposed Prometheus
  author: dhiyaneshDK,thevillagehacker
  severity: low
  description: Prometheus instance is exposed.
  metadata:
    max-request: 3
  tags: prometheus,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/prometheus"
      - "{{BaseURL}}/actuator/prometheus"
      - "{{BaseURL}}/actuator/prometheus;%2f..%2f..%2f"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - 'gateway_request_total'
          - 'logback_events_total'
        condition: or

      - type: status
        status:
          - 200
# digest: 490a004630440220538d6f4cd86e46ed8707cde073651b3a9de72ea41d1386efe4e1ef4e464c636c02202c02e1a54728f0fbbf3ce1fcc914afd09947f2baf0d09f19a1e5d9530b8a27b6:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_prometheus-log-exposed-prometheus.yaml`](../../pocs/2025/2025_prometheus-log-exposed-prometheus.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/prometheus/prometheus-log.yaml
- https://www.sysdig.com/blog/exposed-prometheus-exploit-kubernetes-kubeconeu
- https://hackerone.com/reports/1200583
- https://www.acunetix.com/vulnerabilities/web/unrestricted-access-to-prometheus-metrics/
- https://jfrog.com/blog/dont-let-prometheus-steal-your-fire/
- https://www.aquasec.com/blog/300000-prometheus-servers-and-exporters-exposed-to-dos-attacks/
- https://prometheus.io/docs/operating/security/
- https://www.akto.io/test/exposed-prometheus-metrics
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/prometheus-log.yaml
