---
title: 'k8s-liveness-probe-not-configured: Liveness Probe Not Configured in Deployments'
cve: ''
severity: 中危
type: ''
vendor: ''
product: k8s
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/kubernetes/deployments/k8s-liveness-probe-not-configured.yaml
biupoc_url: https://poc.biu.life/ti/5brYgMWnrm_aenC9xWLVndWe97_V4ClozjOxnloSSsEKKCaWw-BeWB0eMuplbpni0V52OyeL9RSQ1hY9zPBTMgRnrmJfC-uwvNYwh4XCh0MWXTeXV0VZBg
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.9.0
- https://nuclei-templates.com/vulnerability/dast/
- https://kubernetes.io/docs/tasks/configure-pod-container/configure-liveness-readiness-startup-probes/
- https://www.groundcover.com/blog/kubernetes-liveness-probe
- https://www.apptio.com/blog/kubernetes-liveness-probe/
- https://kubernetes.io/docs/concepts/configuration/liveness-readiness-startup-probes/
---

# k8s-liveness-probe-not-configured: Liveness Probe Not Configured in Deployments

> 数据来源：[BiuPoC](https://poc.biu.life/ti/5brYgMWnrm_aenC9xWLVndWe97_V4ClozjOxnloSSsEKKCaWw-BeWB0eMuplbpni0V52OyeL9RSQ1hY9zPBTMgRnrmJfC-uwvNYwh4XCh0MWXTeXV0VZBg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：k8s
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checks for missing liveness probes in Kubernetes Deployments, which are essential for managing container health and automatic recovery

## PoC

```yaml
id: k8s-liveness-probe-not-configured

info:
  name: Liveness Probe Not Configured in Deployments
  author: princechaddha
  severity: medium
  description: Checks for missing liveness probes in Kubernetes Deployments, which are essential for managing container health and automatic recovery
  impact: |
    Absence of liveness probes can lead to unresponsive containers remaining in service, potentially degrading application performance and availability.
  remediation: Configure liveness probes for all containers in Kubernetes Deployments to ensure proper health checks and automatic restarts of failing containers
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
        if (!deployment.spec.template.spec.containers.some(container => container.livenessProbe)) {
          let result = (`Deployment '${deployment.metadata.name}' in namespace '${deployment.metadata.namespace}' lacks a configured liveness probe.`);
          Export(result);
        }

    extractors:
      - type: dsl
        dsl:
          - response
# digest: 4b0a00483046022100e2c6ab8810c08dce9356f0c3916aa1f7700aa54c41567271f6842ffc361a88b30221008d909d1eb145ab1e69dafd980061b781bba8bc4fe3edbb0283cbac9e1bee4042:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_k8s-liveness-probe-not-configured-liveness-probe-not-configured-in-deployments.yaml`](../../pocs/2025/2025_k8s-liveness-probe-not-configured-liveness-probe-not-configured-in-deployments.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/kubernetes/deployments/k8s-liveness-probe-not-configured.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.9.0
- https://nuclei-templates.com/vulnerability/dast/
- https://kubernetes.io/docs/tasks/configure-pod-container/configure-liveness-readiness-startup-probes/
- https://www.groundcover.com/blog/kubernetes-liveness-probe
- https://www.apptio.com/blog/kubernetes-liveness-probe/
- https://kubernetes.io/docs/concepts/configuration/liveness-readiness-startup-probes/
