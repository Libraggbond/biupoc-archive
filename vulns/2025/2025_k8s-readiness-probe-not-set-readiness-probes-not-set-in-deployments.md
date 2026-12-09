---
title: 'k8s-readiness-probe-not-set: Readiness Probes not set in Deployments'
cve: ''
severity: 中危
type: ''
vendor: ''
product: Readiness Probes
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/kubernetes/deployments/k8s-readiness-probe-not-set.yaml
biupoc_url: https://poc.biu.life/ti/32AD9ZdOT6As0PWX-KiL71YG4_xy76kUbA1le2hK1pUc9v-WRKXcyXaSHaXqC2Hx38Ud7ecpu1nXVXF6lsx_rwtR34LED679SaT_u2KSym21
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.9.0
- https://kubernetes.io/docs/tasks/configure-pod-container/configure-liveness-readiness-startup-probes/
- https://www.apptio.com/blog/kubernetes-readiness-probe/
- https://cloud.google.com/blog/products/containers-kubernetes/kubernetes-best-practices-setting-up-health-checks-with-readiness-and-liveness-probes
- https://kodekloud.com/blog/kubernetes-readiness-probe/
- https://www.groundcover.com/blog/kubernetes-readiness-probe
- https://medium.com/@muppedaanvesh/a-hands-on-guide-to-kubernetes-probes-liveness-readiness-and-startup-probes-ee047ebab504
- https://github.com/projectdiscovery/nuclei-templates
- https://resolve.ai/glossary/how-to-debug-kubernetes-probe-issues
- https://stackoverflow.com/questions/57386092/kubernetes-readiness-probe-not-working-for-deployment
---

# k8s-readiness-probe-not-set: Readiness Probes not set in Deployments

> 数据来源：[BiuPoC](https://poc.biu.life/ti/32AD9ZdOT6As0PWX-KiL71YG4_xy76kUbA1le2hK1pUc9v-WRKXcyXaSHaXqC2Hx38Ud7ecpu1nXVXF6lsx_rwtR34LED679SaT_u2KSym21) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Readiness Probes
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checks for missing readiness probes in Kubernetes Deployments, which can lead to traffic being sent to unready containers

## PoC

```yaml
id: k8s-readiness-probe-not-set

info:
  name: Readiness Probes not set in Deployments
  author: princechaddha
  severity: medium
  description: Checks for missing readiness probes in Kubernetes Deployments, which can lead to traffic being sent to unready containers
  impact: |
    Not configuring readiness probes in Kubernetes Deployments can result in the routing of traffic to containers that are not ready to handle requests, leading to potential downtime or degraded performance.
  remediation: |
    Define readiness probes in all containers within your Kubernetes Deployments to ensure that traffic is only routed to containers that are fully prepared to handle it.
  reference:
    - https://kubernetes.io/docs/tasks/configure-pod-container/configure-liveness-readiness-startup-probes/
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
        if (!deployment.spec.template.spec.containers.some(container => container.readinessProbe)) {
          let result = (`Deployment '${deployment.metadata.name}' in namespace '${deployment.metadata.namespace}' lacks readiness probes.`);
          Export(result);
        }

    extractors:
      - type: dsl
        dsl:
          - response
# digest: 4a0a00473045022100f3532be79d2d779078d270835cb31ea360eff95e2f13306d2b3366fe00a0315502207244b4f487c1d958cfbbbed085d102f15cce534c60ac42e17b962851b1bd5b30:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_k8s-readiness-probe-not-set-readiness-probes-not-set-in-deployments.yaml`](../../pocs/2025/2025_k8s-readiness-probe-not-set-readiness-probes-not-set-in-deployments.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/kubernetes/deployments/k8s-readiness-probe-not-set.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.9.0
- https://kubernetes.io/docs/tasks/configure-pod-container/configure-liveness-readiness-startup-probes/
- https://www.apptio.com/blog/kubernetes-readiness-probe/
- https://cloud.google.com/blog/products/containers-kubernetes/kubernetes-best-practices-setting-up-health-checks-with-readiness-and-liveness-probes
- https://kodekloud.com/blog/kubernetes-readiness-probe/
- https://www.groundcover.com/blog/kubernetes-readiness-probe
- https://medium.com/@muppedaanvesh/a-hands-on-guide-to-kubernetes-probes-liveness-readiness-and-startup-probes-ee047ebab504
- https://github.com/projectdiscovery/nuclei-templates
- https://resolve.ai/glossary/how-to-debug-kubernetes-probe-issues
- https://stackoverflow.com/questions/57386092/kubernetes-readiness-probe-not-working-for-deployment
