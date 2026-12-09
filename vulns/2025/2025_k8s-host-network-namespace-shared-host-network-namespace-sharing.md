---
title: 'k8s-host-network-namespace-shared: Host Network Namespace Sharing'
cve: ''
severity: 高危
type: ''
vendor: ''
product: k8s host network namespace shared
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/kubernetes/pods/k8s-host-network-namespace-shared.yaml
biupoc_url: https://poc.biu.life/ti/WwwWGgQoq_J6E_pINjZ9b-qIwLi9yCMky7QmIENbeuLQHPVG1S9XsmjZcgGJWTwUO8o--8_tRz-1NlLvPtkqZ6kvpvwqE2twQ-lfwg
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.9.0
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/kubernetes-policies/kubernetes-policy-index/bc-k8s-4
- https://docs.kics.io/2.1.1/queries/kubernetes-queries/6b6bdfb3-c3ae-44cb-88e4-7405c1ba2c8a/
- https://hub.datree.io/built-in-rules/prevent-using-host-network
- https://docs.datadoghq.com/security/default_rules/qet-z9y-rwq/
- https://support.icompaas.com/support/solutions/articles/62000234629-minimize-the-admission-of-containers-wishing-to-share-the-host-network-namespace
- https://lambda.mu/hostports_and_hostnetwork/
- https://chimbu.medium.com/enable-internal-cluster-dns-resolution-for-pods-using-hostnetwork-in-kubernetes-845d714f465e
- https://github.com/kubernetes-sigs/kind/issues/2430
- https://kubeblocks.io/blog/5-network-modes-for-kubeblocks-for-redis
---

# k8s-host-network-namespace-shared: Host Network Namespace Sharing

> 数据来源：[BiuPoC](https://poc.biu.life/ti/WwwWGgQoq_J6E_pINjZ9b-qIwLi9yCMky7QmIENbeuLQHPVG1S9XsmjZcgGJWTwUO8o--8_tRz-1NlLvPtkqZ6kvpvwqE2twQ-lfwg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：k8s host network namespace shared
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checks if containers in Kubernetes Pods are configured to share the host's network namespace, which can lead to security risks.

## PoC

```yaml
id: k8s-host-network-namespace-shared

info:
  name: Host Network Namespace Sharing
  author: princechaddha
  severity: high
  description: Checks if containers in Kubernetes Pods are configured to share the host's network namespace, which can lead to security risks.
  impact: |
    Sharing the host's network namespace allows containers to access the host network directly. This can lead to potential security breaches as containers might bypass network policies and gain unrestricted network access on the host.
  remediation: |
    Ensure that the 'hostNetwork' field is set to false in all Kubernetes Pods to prevent containers from sharing the host's network namespace.
  reference:
    - https://kubernetes.io/docs/concepts/policy/pod-security-policy/#host-namespaces
  tags: cloud,devops,kubernetes,k8s,devsecops,namespace,k8s-cluster-security

flow: |
  code(1);
  for (let pod of template.items) {
    set("pod", pod)
    javascript(1);
  }

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: kubectl get pods --all-namespaces --output=json
    extractors:
      - type: json
        name: items
        internal: true
        json:
          - '.items[]'

javascript:
  - code: |
        pod = JSON.parse(template.pod);
        if (pod.spec.hostNetwork) {
          let result = (`Pod '${pod.metadata.name}' in namespace '${pod.metadata.namespace}' is configured to share the host's network namespace.`);
          Export(result);
        }
    extractors:
      - type: dsl
        dsl:
          - response
# digest: 4b0a00483046022100ca31186bc7f6e7e4f4b0bab5938837036faab80fd82c3c7b983da569c0054a4b0221009c8bb3e91dfda83ef8a8ae1cdb73ebe4f203741a0f8fa8165b9a060a127f0b1b:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_k8s-host-network-namespace-shared-host-network-namespace-sharing.yaml`](../../pocs/2025/2025_k8s-host-network-namespace-shared-host-network-namespace-sharing.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/kubernetes/pods/k8s-host-network-namespace-shared.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.9.0
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/kubernetes-policies/kubernetes-policy-index/bc-k8s-4
- https://docs.kics.io/2.1.1/queries/kubernetes-queries/6b6bdfb3-c3ae-44cb-88e4-7405c1ba2c8a/
- https://hub.datree.io/built-in-rules/prevent-using-host-network
- https://docs.datadoghq.com/security/default_rules/qet-z9y-rwq/
- https://support.icompaas.com/support/solutions/articles/62000234629-minimize-the-admission-of-containers-wishing-to-share-the-host-network-namespace
- https://lambda.mu/hostports_and_hostnetwork/
- https://chimbu.medium.com/enable-internal-cluster-dns-resolution-for-pods-using-hostnetwork-in-kubernetes-845d714f465e
- https://github.com/kubernetes-sigs/kind/issues/2430
- https://kubeblocks.io/blog/5-network-modes-for-kubeblocks-for-redis
