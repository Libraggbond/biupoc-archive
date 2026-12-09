---
title: 'k8s-cpu-requests-not-set: CPU Requests not set in Deployments'
cve: ''
severity: 中危
type: ''
vendor: ''
product: k8s
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/kubernetes/deployments/k8s-cpu-requests-not-set.yaml
biupoc_url: https://poc.biu.life/ti/CiboUXMIh0iXM9m5lm0tFIxJlx2t96Hfq5c-0l7Y4ssSxZ0jSHhWV8Skr-t2oeDzzeW2p0ZYXOUZEr_Z82GEqp8p6kYSjcQ2oqG58AY
references:
- https://docs.kics.io/2.1.9/queries/kubernetes-queries/ca469dd4-c736-448f-8ac1-30a642705e0a/
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.9.0
- https://nuclei-templates.com/vulnerability/dast/
- https://kubernetes.io/docs/concepts/configuration/manage-resources-containers/
- https://www.datadoghq.com/blog/kubernetes-cpu-requests-limits/
- https://cloud.google.com/blog/products/containers-kubernetes/kubernetes-best-practices-resource-requests-and-limits
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/kubernetes-policies/kubernetes-policy-index/bc-k8s-9
- https://www.gremlin.com/blog/how-to-set-cpu-requests-kubernetes-pods
- https://devtron.ai/blog/configuring-requests-and-limits-in-kubernetes-deployments/
- https://medium.com/@betz.mark/understanding-resource-limits-in-kubernetes-cpu-time-9eff74d3161b
---

# k8s-cpu-requests-not-set: CPU Requests not set in Deployments

> 数据来源：[BiuPoC](https://poc.biu.life/ti/CiboUXMIh0iXM9m5lm0tFIxJlx2t96Hfq5c-0l7Y4ssSxZ0jSHhWV8Skr-t2oeDzzeW2p0ZYXOUZEr_Z82GEqp8p6kYSjcQ2oqG58AY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：k8s
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checks for missing CPU requests in Kubernetes Deployments, which can lead to inadequate scheduling and resource allocation.

## PoC

```yaml
id: k8s-cpu-requests-not-set

info:
  name: CPU Requests not set in Deployments
  author: princechaddha
  severity: medium
  description: Checks for missing CPU requests in Kubernetes Deployments, which can lead to inadequate scheduling and resource allocation.
  impact: |
    Missing CPU requests in Kubernetes Deployments can cause poor scheduling decisions and suboptimal resource allocation, potentially leading to degraded application performance.
  remediation: |
    Set CPU requests for all containers in Kubernetes Deplayments to ensure efficient scheduling and resource allocation.
  reference:
    - https://kubernetes.io/docs/tasks/configure-pod-container/assign-cpu-resource/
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
        if (!deployment.spec.template.spec.containers.some(container => container.resources && container.resources.requests && container.resources.requests.cpu)) {
          let result = (`Deployment '${deployment.metadata.name}' in namespace '${deployment.metadata.namespace}' lacks CPU requests.`);
          Export(result);
        }

    extractors:
      - type: dsl
        dsl:
          - response
# digest: 4a0a00473045022001ebebc6619f3db3dc9ca5e25aacadd7327988e4b095b3d6fb58ac3cddad85be022100cd14263e3f4420db97d978a0920b6281ffe9c203b3bf46a0aec23801cbe860a6:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_k8s-cpu-requests-not-set-cpu-requests-not-set-in-deployments.yaml`](../../pocs/2025/2025_k8s-cpu-requests-not-set-cpu-requests-not-set-in-deployments.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/kubernetes/deployments/k8s-cpu-requests-not-set.yaml
- https://docs.kics.io/2.1.9/queries/kubernetes-queries/ca469dd4-c736-448f-8ac1-30a642705e0a/
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.9.0
- https://nuclei-templates.com/vulnerability/dast/
- https://kubernetes.io/docs/concepts/configuration/manage-resources-containers/
- https://www.datadoghq.com/blog/kubernetes-cpu-requests-limits/
- https://cloud.google.com/blog/products/containers-kubernetes/kubernetes-best-practices-resource-requests-and-limits
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/kubernetes-policies/kubernetes-policy-index/bc-k8s-9
- https://www.gremlin.com/blog/how-to-set-cpu-requests-kubernetes-pods
- https://devtron.ai/blog/configuring-requests-and-limits-in-kubernetes-deployments/
- https://medium.com/@betz.mark/understanding-resource-limits-in-kubernetes-cpu-time-9eff74d3161b
