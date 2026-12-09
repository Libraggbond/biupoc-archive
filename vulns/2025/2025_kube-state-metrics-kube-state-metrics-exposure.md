---
title: 'kube-state-metrics: Kube State Metrics Exposure'
cve: ''
severity: 低危
type: ''
vendor: kubernetes
product: kube-state-metrics
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/kubernetes/kube-state-metrics.yaml
biupoc_url: https://poc.biu.life/ti/OLO8VPy06I29XNE5Zlh1hTbW6XVrrxaq9KQbYClbqo12nTda4U6qSIc-o2Y-V_z3eiNqrh7uCmCxJivUxK6l
references:
- https://github.com/kubernetes/kube-state-metrics
- https://kubernetes.io/docs/concepts/cluster-administration/kube-state-metrics/
- https://github.com/kubernetes/kube-state-metrics/blob/main/docs/README.md
- https://github.com/advisories/GHSA-2v6x-frw8-7r7f
- https://signoz.io/guides/kube-state-metrics/
- https://observability.thomasriley.co.uk/monitoring-kubernetes/metrics/kube-state-metrics/
- https://www.miggo.io/vulnerability-database/cve/CVE-2019-10223
- https://github.com/kubernetes/kube-state-metrics/security
- https://app.opencve.io/cve/?product=kube-state-metrics&vendor=kubernetes
---

# kube-state-metrics: Kube State Metrics Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/OLO8VPy06I29XNE5Zlh1hTbW6XVrrxaq9KQbYClbqo12nTda4U6qSIc-o2Y-V_z3eiNqrh7uCmCxJivUxK6l) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：kube-state-metrics
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

An attacker can detect the public instance of a Kube-State-Metrics metrics. The Kubernetes API server exposes data about the count, health, and availability of pods, nodes, and other Kubernetes objects.

## PoC

```yaml
id: kube-state-metrics

info:
  name: Kube State Metrics Exposure
  author: ja1sh
  severity: low
  description: |
    An attacker can detect the public instance of a Kube-State-Metrics metrics. The Kubernetes API server exposes data about the count, health, and availability of pods, nodes, and other Kubernetes objects.
  classification:
    cpe: cpe:2.3:a:kubernetes:kube-state-metrics:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: kubernetes
    product: kube-state-metrics
    shodan-query: title:Kube-state-metrics
  tags: misconfig,exposure,kube-state-metrics,k8s,kubernetes,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/metrics"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - kube-state-metrics
          - go_goroutines
        condition: and

      - type: status
        status:
          - 200
# digest: 490a00463044022011fec2ccc98c4f7a96adef8038f13d0e2ab5c5b0bf2b8689dd495b623b125e20022078822985e80bfca0373fb6a14a0d4ee49a7e4e063449860ab384f81a638d3682:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_kube-state-metrics-kube-state-metrics-exposure.yaml`](../../pocs/2025/2025_kube-state-metrics-kube-state-metrics-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/kubernetes/kube-state-metrics.yaml
- https://github.com/kubernetes/kube-state-metrics
- https://kubernetes.io/docs/concepts/cluster-administration/kube-state-metrics/
- https://github.com/kubernetes/kube-state-metrics/blob/main/docs/README.md
- https://github.com/advisories/GHSA-2v6x-frw8-7r7f
- https://signoz.io/guides/kube-state-metrics/
- https://observability.thomasriley.co.uk/monitoring-kubernetes/metrics/kube-state-metrics/
- https://www.miggo.io/vulnerability-database/cve/CVE-2019-10223
- https://github.com/kubernetes/kube-state-metrics/security
- https://app.opencve.io/cve/?product=kube-state-metrics&vendor=kubernetes
