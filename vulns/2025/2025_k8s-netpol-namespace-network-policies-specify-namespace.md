---
title: 'k8s-netpol-namespace: Network Policies specify namespace'
cve: ''
severity: 中危
type: ''
vendor: ''
product: k8s
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/kubernetes/network-policies/k8s-netpol-namespace.yaml
biupoc_url: https://poc.biu.life/ti/T-CAhvT35B4w9M2pU0l7KDgpXbfXkba_vvRa59acpgbWgA35K0dlbaymjcn46eZ3UByNhJUTxZQ29oSmTxdHX9S02JcycIAjTw
references:
- https://kubernetes.io/docs/concepts/services-networking/network-policies/
- https://github.com/ahmetb/kubernetes-network-policy-recipes/blob/master/05-allow-traffic-from-all-namespaces.md
- https://medium.com/@stephenoroy/kubernetes-networkpolicies-namespace-based-traffic-control-in-action-0c42a9a0af28
- https://docs.tigera.io/calico/latest/network-policy/get-started/kubernetes-policy/kubernetes-network-policy
- https://spacelift.io/blog/kubernetes-network-policy
- https://stackoverflow.com/questions/70771806/kubernetes-network-policy-allow-communication-within-namespace
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.9.0
---

# k8s-netpol-namespace: Network Policies specify namespace

> 数据来源：[BiuPoC](https://poc.biu.life/ti/T-CAhvT35B4w9M2pU0l7KDgpXbfXkba_vvRa59acpgbWgA35K0dlbaymjcn46eZ3UByNhJUTxZQ29oSmTxdHX9S02JcycIAjTw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：k8s
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checks for Kubernetes Network Policies that do not specify a namespace, which can lead to potential misconfigurations and security issues.

## PoC

```yaml
id: k8s-netpol-namespace

info:
  name: Network Policies specify namespace
  author: princechaddha
  severity: medium
  description: Checks for Kubernetes Network Policies that do not specify a namespace, which can lead to potential misconfigurations and security issues.
  impact: |
    Omitting the namespace in Network Policies can cause the policies to apply incorrectly, potentially exposing Kubernetes resources to unauthorized access. This poses a security risk by not isolating network traffic properly within the cluster.
  remediation: |
    Ensure that all Network Policies explicitly define a namespace to maintain proper network isolation and security boundaries.
  reference:
    - https://kubernetes.io/docs/concepts/services-networking/network-policies/
  tags: cloud,devops,kubernetes,devsecops,k8s,k8s-cluster-security

flow: |
  code(1);
  for (let policy of template.items) {
    set("policy", policy)
    javascript(1);
  }

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: kubectl get netpol --all-namespaces --output=json
    extractors:
      - type: json
        name: items
        internal: true
        json:
          - '.items[] | {policy: .metadata.name, namespace: .metadata.namespace}'

javascript:
  - code: |
        let policyData = JSON.parse(template.policy);
        if (!policyData.namespace) {
          let result = (`Network Policy '${policyData.policy}' does not specify a namespace.`);
          Export(result);
        }

    extractors:
      - type: dsl
        dsl:
          - response
# digest: 4a0a00473045022100c0203a10be2836dd6c5844ac06dbaecf898af5e6f32df09cf5a6032b415228840220759ec592dedbcd5f096e9524206633f430d84f66b0eeeee874967ca882b0fc31:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_k8s-netpol-namespace-network-policies-specify-namespace.yaml`](../../pocs/2025/2025_k8s-netpol-namespace-network-policies-specify-namespace.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/kubernetes/network-policies/k8s-netpol-namespace.yaml
- https://kubernetes.io/docs/concepts/services-networking/network-policies/
- https://github.com/ahmetb/kubernetes-network-policy-recipes/blob/master/05-allow-traffic-from-all-namespaces.md
- https://medium.com/@stephenoroy/kubernetes-networkpolicies-namespace-based-traffic-control-in-action-0c42a9a0af28
- https://docs.tigera.io/calico/latest/network-policy/get-started/kubernetes-policy/kubernetes-network-policy
- https://spacelift.io/blog/kubernetes-network-policy
- https://stackoverflow.com/questions/70771806/kubernetes-network-policy-allow-communication-within-namespace
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.9.0
