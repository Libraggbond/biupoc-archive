---
title: 'k8s-memory-requests-not-set: Memory requests not set in Deployments'
cve: ''
severity: 中危
type: ''
vendor: ''
product: k8s
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/kubernetes/deployments/k8s-memory-requests-not-set.yaml
biupoc_url: https://poc.biu.life/ti/dplh_rc6iN5YjuO8oXS_v8mw-PhjpakwvIrWFvN3N055Nz9p4cNDvEVCmhND4VyZpQcCS0YyvdbwqlRfWqavn-baP7KQGIjzwqnO2EivJA
references:
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/kubernetes-policies/kubernetes-policy-index/bc-k8s-11
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.9.0
- https://nuclei-templates.com/vulnerability/dast/
- https://kubernetes.io/docs/concepts/configuration/manage-resources-containers/
- https://dev.to/thenjdevopsguy/impacts-of-not-setting-requests-limits-and-quotas-5f4b
- https://cloud.google.com/blog/products/containers-kubernetes/kubernetes-best-practices-resource-requests-and-limits
- https://www.cncf.io/blog/2022/10/20/kubernetes-best-practice-how-to-correctly-set-resource-requests-and-limits/
- https://devtron.ai/blog/configuring-requests-and-limits-in-kubernetes-deployments/
- https://medium.com/@betz.mark/understanding-resource-limits-in-kubernetes-memory-6b41e9a955f9
- https://thenewstack.io/how-kubernetes-memory-requests-and-limits-actually-work/
---

# k8s-memory-requests-not-set: Memory requests not set in Deployments

> 数据来源：[BiuPoC](https://poc.biu.life/ti/dplh_rc6iN5YjuO8oXS_v8mw-PhjpakwvIrWFvN3N055Nz9p4cNDvEVCmhND4VyZpQcCS0YyvdbwqlRfWqavn-baP7KQGIjzwqnO2EivJA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：k8s
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checks for missing memory requests in Kubernetes Deployments, which can lead to inefficient scheduling and potential node resource exhaustion.

## PoC

```yaml
id: k8s-memory-requests-not-set

info:
  name: Memory requests not set in Deployments
  author: princechaddha
  severity: medium
  description: Checks for missing memory requests in Kubernetes Deployments, which can lead to inefficient scheduling and potential node resource exhaustion.
  impact: |
    Missing memory requests in Kubernetes Deployments can lead to inefficient pod scheduling, causing potential resource exhaustion on nodes.
  remediation: Set memory requests for all containers in Kubernetes Deployments to ensure efficient pod scheduling and node resource utilization.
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
        if (!deployment.spec.template.spec.containers.some(container => container.resources && container.resources.requests && container.resources.requests.memory)) {
          let result = (`Deployment '${deployment.metadata.name}' in namespace '${deployment.metadata.namespace}' lacks memory requests.`);
          Export(result);
        }

    extractors:
      - type: dsl
        dsl:
          - response
# digest: 4a0a0047304502205602a0a19879241d008fc1aaf0ed232e3be8bcd179691ab58029f3fb07f993a20221008bbc1bff8a78a075a98faebe1e569c2ae315cf029164191da379768f1c03c417:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_k8s-memory-requests-not-set-memory-requests-not-set-in-deployments.yaml`](../../pocs/2025/2025_k8s-memory-requests-not-set-memory-requests-not-set-in-deployments.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/kubernetes/deployments/k8s-memory-requests-not-set.yaml
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/kubernetes-policies/kubernetes-policy-index/bc-k8s-11
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.9.0
- https://nuclei-templates.com/vulnerability/dast/
- https://kubernetes.io/docs/concepts/configuration/manage-resources-containers/
- https://dev.to/thenjdevopsguy/impacts-of-not-setting-requests-limits-and-quotas-5f4b
- https://cloud.google.com/blog/products/containers-kubernetes/kubernetes-best-practices-resource-requests-and-limits
- https://www.cncf.io/blog/2022/10/20/kubernetes-best-practice-how-to-correctly-set-resource-requests-and-limits/
- https://devtron.ai/blog/configuring-requests-and-limits-in-kubernetes-deployments/
- https://medium.com/@betz.mark/understanding-resource-limits-in-kubernetes-memory-6b41e9a955f9
- https://thenewstack.io/how-kubernetes-memory-requests-and-limits-actually-work/
