---
title: 'kubernetes-resource-report: Detect Overview Kubernetes Resource Report'
cve: ''
severity: 中危
type: ''
vendor: ''
product: Kubernetes Resource Report
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/kubernetes/kubernetes-resource-report.yaml
biupoc_url: https://poc.biu.life/ti/jNXEsGdCt3k7zHCPNrRh8hvlzH9RiVldMpGUlySdduBu1ZOVgmvvTjdGhtwMOcvfkmkNIeKqjdtfMRU2VTKsVFJXZGG5I4Sbev4NcA
references:
- https://github.com/hjacobs/kube-resource-report
- https://codeberg.org/hjacobs/kube-resource-report
- https://rtfm.co.ua/en/kubernetes-cluster-cost-monitoring-kubernetes-resource-report-and-kubecost/
- https://itnext.io/kubernetes-cluster-cost-monitoring-kubernetes-resource-report-and-kubecost-eca14a05634
- https://artifacthub.io/packages/helm/slamdev/kube-resource-report
- https://www.apptio.com/topics/kubernetes/cost-optimization/resource-report/
- https://medium.com/@prasenjitsarkar_79320/access-your-resource-report-for-oracle-kubernetes-engine-5b9b0c553681
---

# kubernetes-resource-report: Detect Overview Kubernetes Resource Report

> 数据来源：[BiuPoC](https://poc.biu.life/ti/jNXEsGdCt3k7zHCPNrRh8hvlzH9RiVldMpGUlySdduBu1ZOVgmvvTjdGhtwMOcvfkmkNIeKqjdtfMRU2VTKsVFJXZGG5I4Sbev4NcA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Kubernetes Resource Report
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Information Disclosure of Kubernetes Resource Report

## PoC

```yaml
id: kubernetes-resource-report

info:
  name: Detect Overview Kubernetes Resource Report
  author: pussycat0x
  severity: medium
  description: Information Disclosure of Kubernetes Resource Report
  metadata:
    max-request: 1
  tags: kubernetes,exposure,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "Overview - Kubernetes Resource Report"

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100d5d5df80eb856a35de24b821f95fd5e01e85b2707e8908115bb9965feb5a789f02200543bd9dba4659511139adecc3c9ac4b92a42bd64eba08ef2e31c2e74744ba46:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_kubernetes-resource-report-detect-overview-kubernetes-resource-report.yaml`](../../pocs/2025/2025_kubernetes-resource-report-detect-overview-kubernetes-resource-report.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/kubernetes/kubernetes-resource-report.yaml
- https://github.com/hjacobs/kube-resource-report
- https://codeberg.org/hjacobs/kube-resource-report
- https://rtfm.co.ua/en/kubernetes-cluster-cost-monitoring-kubernetes-resource-report-and-kubecost/
- https://itnext.io/kubernetes-cluster-cost-monitoring-kubernetes-resource-report-and-kubecost-eca14a05634
- https://artifacthub.io/packages/helm/slamdev/kube-resource-report
- https://www.apptio.com/topics/kubernetes/cost-optimization/resource-report/
- https://medium.com/@prasenjitsarkar_79320/access-your-resource-report-for-oracle-kubernetes-engine-5b9b0c553681
