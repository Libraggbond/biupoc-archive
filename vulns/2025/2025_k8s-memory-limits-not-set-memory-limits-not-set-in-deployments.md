---
title: 'k8s-memory-limits-not-set: Memory limits not set in Deployments'
cve: ''
severity: 中危
type: ''
vendor: ''
product: k8s memory limits not set
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/kubernetes/deployments/k8s-memory-limits-not-set.yaml
biupoc_url: https://poc.biu.life/ti/BuIzg9ei7gGhY6bBccBSRm3hTSfglBidXHWxI4kEqEl5WwbSMAQ1sHC1RJ_ose5G4PRrb-9Q_BuR6utyJ0J10r7XnMYB_v9HiX-V8rA
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.9.0
- https://nuclei-templates.com/vulnerability/dast/
- https://kubernetes.io/docs/concepts/configuration/manage-resources-containers/
- https://stackoverflow.com/questions/76733975/why-set-memory-limit-in-kubernetes
- https://medium.com/@betz.mark/understanding-resource-limits-in-kubernetes-memory-6b41e9a955f9
- https://dev.to/thenjdevopsguy/impacts-of-not-setting-requests-limits-and-quotas-5f4b
- https://www.groundcover.com/blog/kubernetes-requests-vs-limits
- https://home.robusta.dev/blog/kubernetes-memory-limit
- https://cloud.google.com/blog/products/containers-kubernetes/kubernetes-best-practices-resource-requests-and-limits
- https://devtron.ai/blog/configuring-requests-and-limits-in-kubernetes-deployments/
---

# k8s-memory-limits-not-set: Memory limits not set in Deployments

> 数据来源：[BiuPoC](https://poc.biu.life/ti/BuIzg9ei7gGhY6bBccBSRm3hTSfglBidXHWxI4kEqEl5WwbSMAQ1sHC1RJ_ose5G4PRrb-9Q_BuR6utyJ0J10r7XnMYB_v9HiX-V8rA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：k8s memory limits not set
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checks for missing memory limits in Kubernetes Deployments, which can lead to resource contention and instability

## PoC

```yaml
id: k8s-memory-limits-not-set

info:
  name: Memory limits not set in Deployments
  author: princechaddha
  severity: medium
  description: Checks for missing memory limits in Kubernetes Deployments, which can lead to resource contention and instability
  impact: |
    Missing memory limits in Kubernetes Deployments can cause resource contention and potential application instability.
  remediation: Set memory limits for all containers in Kubernetes Deployments to ensure resource management and application stability
  reference:
    - https://kubernetes.io/docs/tasks/configure-pod-container/assign-memory-resource/
  tags: cloud,devops,kubernetes,k8s,devsecops,deployments,k8s-cluster-security

flow: |
  code(1);
  for (let deployment of template.items) {
    set("deployment",deployment)
    javascript(1);
  }

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: kubectl get deployments --all-namespaces --output=json
    extractors:
      - type: json
        name: items
        internal: true
        json:
          - '.items[]'

javascript:
  - code: |
        deployment = JSON.parse(template.deployment);
        if (!deployment.spec.template.spec.containers.some(container => container.resources && container.resources.limits && container.resources.limits.memory)) {
          let result = (`Deployment '${deployment.metadata.name}' in namespace '${deployment.metadata.namespace}' lacks memory limits.`);
          Export(result);
        }

    extractors:
      - type: dsl
        dsl:
          - response
# digest: 4a0a004730450220485b39477db2add4c8b95137fdefbc18dfdf63c61ce89bbbaca68d6fad7396c802210099c2bd9d765e71dcc8e1009f9f23fe307c825c8f2d700e55587c3047974732a0:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_k8s-memory-limits-not-set-memory-limits-not-set-in-deployments.yaml`](../../pocs/2025/2025_k8s-memory-limits-not-set-memory-limits-not-set-in-deployments.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/kubernetes/deployments/k8s-memory-limits-not-set.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.9.0
- https://nuclei-templates.com/vulnerability/dast/
- https://kubernetes.io/docs/concepts/configuration/manage-resources-containers/
- https://stackoverflow.com/questions/76733975/why-set-memory-limit-in-kubernetes
- https://medium.com/@betz.mark/understanding-resource-limits-in-kubernetes-memory-6b41e9a955f9
- https://dev.to/thenjdevopsguy/impacts-of-not-setting-requests-limits-and-quotas-5f4b
- https://www.groundcover.com/blog/kubernetes-requests-vs-limits
- https://home.robusta.dev/blog/kubernetes-memory-limit
- https://cloud.google.com/blog/products/containers-kubernetes/kubernetes-best-practices-resource-requests-and-limits
- https://devtron.ai/blog/configuring-requests-and-limits-in-kubernetes-deployments/
