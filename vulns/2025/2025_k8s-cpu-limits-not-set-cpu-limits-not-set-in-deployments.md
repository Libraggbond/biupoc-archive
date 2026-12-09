---
title: 'k8s-cpu-limits-not-set: CPU limits not set in Deployments'
cve: ''
severity: 中危
type: ''
vendor: ''
product: k8s-cpu-limits-not-set
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/kubernetes/deployments/k8s-cpu-limits-not-set.yaml
biupoc_url: https://poc.biu.life/ti/x_I6uUkFpz975m5TUVHtdzz8iJHjNozVjLLnwkL1n35b-EvGxE81TRRBhs1kC2mq09FLEBKKtmKD_NFGYVoA1DC9Ux7TRQw2yW8
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.9.0
- https://nuclei-templates.com/vulnerability/dast/
- https://home.robusta.dev/blog/stop-using-cpu-limits
- https://medium.com/brain-second/what-happens-if-you-dont-set-a-cpu-limit-in-kubernetes-6f4d97f148f9
- https://www.datadoghq.com/blog/kubernetes-cpu-requests-limits/
- https://dnastacio.medium.com/why-you-should-keep-using-cpu-limits-on-kubernetes-60c4e50dfc61
- https://kubernetes.io/docs/tasks/administer-cluster/manage-resources/cpu-default-namespace/
- https://www.perfectscale.io/blog/kubernetes-cpu-limits
- https://www.flexera.com/blog/finops/kubernetes-cpu-limits-how-they-work-and-should-you-avoid-them/
---

# k8s-cpu-limits-not-set: CPU limits not set in Deployments

> 数据来源：[BiuPoC](https://poc.biu.life/ti/x_I6uUkFpz975m5TUVHtdzz8iJHjNozVjLLnwkL1n35b-EvGxE81TRRBhs1kC2mq09FLEBKKtmKD_NFGYVoA1DC9Ux7TRQw2yW8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：k8s-cpu-limits-not-set
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checks for missing CPU limits in Kubernetes Deployments, which can lead to excessive CPU usage and affect other applications

## PoC

```yaml
id: k8s-cpu-limits-not-set

info:
  name: CPU limits not set in Deployments
  author: princechaddha
  severity: medium
  description: Checks for missing CPU limits in Kubernetes Deployments, which can lead to excessive CPU usage and affect other applications
  impact: |
    Missing CPU limits in Kubernetes Deployments can cause excessive CPU usage that can starve other applications, leading to performance degradation across the cluster.
  remediation: |
    Set CPU limits for all containers in Kubernetes Deployments to ensure fair CPU resource distribution and prevent performance issues.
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
        if (!deployment.spec.template.spec.containers.some(container => container.resources && container.resources.limits && container.resources.limits.cpu)) {
          let result = (`Deployment '${deployment.metadata.name}' in namespace '${deployment.metadata.namespace}' lacks CPU limits.`);
          Export(result);
        }

    extractors:
      - type: dsl
        dsl:
          - response
# digest: 4a0a0047304502206c3a3c7f0f9f56c3d1f8c4a5f9d406f6e237ead7c173b991826750628f6d6e05022100b7a195ad0a73c0d6c2316bdf9ae2357445a5f1ccc3eafd5895a97aae1f0e855f:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_k8s-cpu-limits-not-set-cpu-limits-not-set-in-deployments.yaml`](../../pocs/2025/2025_k8s-cpu-limits-not-set-cpu-limits-not-set-in-deployments.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/kubernetes/deployments/k8s-cpu-limits-not-set.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.9.0
- https://nuclei-templates.com/vulnerability/dast/
- https://home.robusta.dev/blog/stop-using-cpu-limits
- https://medium.com/brain-second/what-happens-if-you-dont-set-a-cpu-limit-in-kubernetes-6f4d97f148f9
- https://www.datadoghq.com/blog/kubernetes-cpu-requests-limits/
- https://dnastacio.medium.com/why-you-should-keep-using-cpu-limits-on-kubernetes-60c4e50dfc61
- https://kubernetes.io/docs/tasks/administer-cluster/manage-resources/cpu-default-namespace/
- https://www.perfectscale.io/blog/kubernetes-cpu-limits
- https://www.flexera.com/blog/finops/kubernetes-cpu-limits-how-they-work-and-should-you-avoid-them/
