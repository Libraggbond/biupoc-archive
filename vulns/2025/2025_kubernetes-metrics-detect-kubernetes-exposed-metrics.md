---
title: 'kubernetes-metrics: Detect Kubernetes Exposed Metrics'
cve: ''
severity: 低危
type: ''
vendor: ''
product: kubernetes-metrics
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/kubernetes/kubernetes-metrics.yaml
biupoc_url: https://poc.biu.life/ti/RjdZbUaTkzBrU-fZpZGLc_gvdzd_j8lY0xN3eAVQxGbG7blLxtRD61DRTf8AOKSC2Ur0vUvnYIlDHEqz_3T0Lg
references:
- https://www.scribd.com/document/750003702/nykaa
- https://kubernetes.io/docs/reference/instrumentation/metrics/
- https://thekubeguy.com/how-does-kubernetes-exposes-metrics-52175dffdeb5
- https://www.cncf.io/blog/2026/03/18/understanding-kubernetes-metrics-best-practices-for-effective-monitoring/
- https://www.sysdig.com/blog/kubernetes-metrics-ingestion
- https://kubernetes.io/docs/concepts/cluster-administration/system-metrics/
- https://github.com/kubernetes/kube-state-metrics
---

# kubernetes-metrics: Detect Kubernetes Exposed Metrics

> 数据来源：[BiuPoC](https://poc.biu.life/ti/RjdZbUaTkzBrU-fZpZGLc_gvdzd_j8lY0xN3eAVQxGbG7blLxtRD61DRTf8AOKSC2Ur0vUvnYIlDHEqz_3T0Lg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：kubernetes-metrics
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Information Disclosure of Garbage Collection

## PoC

```yaml
id: kubernetes-metrics

info:
  name: Detect Kubernetes Exposed Metrics
  author: pussycat0x
  severity: low
  description: Information Disclosure of Garbage Collection
  reference:
    - https://kubernetes.io/docs/concepts/cluster-administration/system-metrics/#metrics-in-kubernetes
  metadata:
    max-request: 1
  tags: kubernetes,exposure,devops,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/metrics"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "namespace"
          - "HELP"
          - "TYPE"
          - "kube"
        condition: and

      - type: status
        status:
          - 200
# digest: 4a0a0047304502206571fe1dce2b3285d9df483a907886cf67bd160ea59726c377554817049f25bc0221008d385e372f27f92cf8632e3704bb049aed42b00b5a1a194acec55498e5dd2033:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_kubernetes-metrics-detect-kubernetes-exposed-metrics.yaml`](../../pocs/2025/2025_kubernetes-metrics-detect-kubernetes-exposed-metrics.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/kubernetes/kubernetes-metrics.yaml
- https://www.scribd.com/document/750003702/nykaa
- https://kubernetes.io/docs/reference/instrumentation/metrics/
- https://thekubeguy.com/how-does-kubernetes-exposes-metrics-52175dffdeb5
- https://www.cncf.io/blog/2026/03/18/understanding-kubernetes-metrics-best-practices-for-effective-monitoring/
- https://www.sysdig.com/blog/kubernetes-metrics-ingestion
- https://kubernetes.io/docs/concepts/cluster-administration/system-metrics/
- https://github.com/kubernetes/kube-state-metrics
