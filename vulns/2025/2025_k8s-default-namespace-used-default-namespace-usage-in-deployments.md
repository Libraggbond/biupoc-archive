---
title: 'k8s-default-namespace-used: Default Namespace Usage in Deployments'
cve: ''
severity: 高危
type: ''
vendor: ''
product: k8s
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/kubernetes/deployments/k8s-default-namespace-used.yaml
biupoc_url: https://poc.biu.life/ti/OuMuSQgd6NLmdBlJMH1t_JKL5bGQjDmaYNw8kj7RrlcfCkdpD70KkMRGSuHmT6c9ftxs12V5kEPMgfSmiB6jnkX0Qw1aHh1g_isil6UT
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.9.0
- https://nuclei-templates.com/vulnerability/dast/
- https://kubernetes.io/docs/concepts/overview/working-with-objects/namespaces/
- https://cloud.google.com/blog/products/containers-kubernetes/kubernetes-best-practices-organizing-with-namespaces
- https://www.wiz.io/academy/container-security/kubernetes-namespaces
- https://github.com/projectdiscovery/nuclei-templates
- https://kubernetes.io/docs/tutorials/cluster-management/namespaces-walkthrough/
- https://release.com/blog/10-kubernetes-namespace-best-practices-to-start-following
---

# k8s-default-namespace-used: Default Namespace Usage in Deployments

> 数据来源：[BiuPoC](https://poc.biu.life/ti/OuMuSQgd6NLmdBlJMH1t_JKL5bGQjDmaYNw8kj7RrlcfCkdpD70KkMRGSuHmT6c9ftxs12V5kEPMgfSmiB6jnkX0Qw1aHh1g_isil6UT) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：k8s
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checks if Kubernetes Deployments are using the default namespace, which can lead to security risks and mismanagement issues.

## PoC

```yaml
id: k8s-default-namespace-used

info:
  name: Default Namespace Usage in Deployments
  author: princechaddha
  severity: high
  description: Checks if Kubernetes Deployments are using the default namespace, which can lead to security risks and mismanagement issues.
  impact: |
    Using the default namespace for Kubernetes Deployments can increase security risks as it might allow broader access than necessary. It also complicates resource management across multiple teams and applications.
  remediation: |
    Avoid using the default namespace for Kubernetes Deployments. Create and specify dedicated namespaces tailored to specific applications or teams to enhance security and manage resources effectively.
  reference:
    - https://kubernetes.io/docs/concepts/overview/working-with-objects/namespaces/
  tags: cloud,devops,kubernetes,k8s,devsecops,namespaces,k8s-cluster-security

flow: |
  code(1);
  for (let deployment of template.items) {
    set("deployment", deployment)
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
        if (deployment.metadata.namespace.toLowerCase() === "default") {
          let result = (`Deployment '${deployment.metadata.name}' is using the default namespace, which is not recommended.`);
          Export(result);
        }

    extractors:
      - type: dsl
        dsl:
          - response
# digest: 4a0a00473045022100b71eb5a7941e4eac93b5edecbbf8c81ef9cd2ec9b2c6690f6dd66dc385a954030220797e5e846a6cf5276a2f7f25a0f6a800dcf23f163b114046373a827a3e070623:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_k8s-default-namespace-used-default-namespace-usage-in-deployments.yaml`](../../pocs/2025/2025_k8s-default-namespace-used-default-namespace-usage-in-deployments.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/kubernetes/deployments/k8s-default-namespace-used.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.9.0
- https://nuclei-templates.com/vulnerability/dast/
- https://kubernetes.io/docs/concepts/overview/working-with-objects/namespaces/
- https://cloud.google.com/blog/products/containers-kubernetes/kubernetes-best-practices-organizing-with-namespaces
- https://www.wiz.io/academy/container-security/kubernetes-namespaces
- https://github.com/projectdiscovery/nuclei-templates
- https://kubernetes.io/docs/tutorials/cluster-management/namespaces-walkthrough/
- https://release.com/blog/10-kubernetes-namespace-best-practices-to-start-following
