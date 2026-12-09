---
title: 'k8s-network-ingress-rules: Define network ingress rules'
cve: ''
severity: 中危
type: ''
vendor: ''
product: k8s network ingress rules
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/kubernetes/network-policies/k8s-network-ingress-rules.yaml
biupoc_url: https://poc.biu.life/ti/FpHSUDNYtwTu6wHbPoyRME1Y0RlNa5yPzOX5t3d3CyeFSd_PCClSbOA6QwiGL0RiQ_uL18iOLtPxd1BmyQNDj0Q
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.9.0
- https://kubernetes.io/docs/concepts/services-networking/network-policies/
- https://kubernetes.io/docs/concepts/services-networking/ingress/
- https://www.redhat.com/en/blog/guide-to-kubernetes-ingress-network-policies
- https://network-policy-api.sigs.k8s.io/reference/spec/
---

# k8s-network-ingress-rules: Define network ingress rules

> 数据来源：[BiuPoC](https://poc.biu.life/ti/FpHSUDNYtwTu6wHbPoyRME1Y0RlNa5yPzOX5t3d3CyeFSd_PCClSbOA6QwiGL0RiQ_uL18iOLtPxd1BmyQNDj0Q) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：k8s network ingress rules
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checks if Kubernetes network policies define specific ingress rules, which can help secure network communication within the cluster.

## PoC

```yaml
id: k8s-network-ingress-rules

info:
  name: Define network ingress rules
  author: princechaddha
  severity: medium
  description: Checks if Kubernetes network policies define specific ingress rules, which can help secure network communication within the cluster.
  impact: |
    Without specific ingress rules defined in network policies, unintended traffic may access pods within the Kubernetes cluster, increasing the risk of malicious activity.
  remediation: |
    Define specific ingress rules in all network policies to control the flow of inbound traffic to pods, ensuring only authorized traffic can access cluster resources.
  reference:
    - https://kubernetes.io/docs/concepts/services-networking/network-policies/
  tags: cloud,devops,kubernetes,security,k8s,k8s-cluster-security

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
    source: kubectl get networkpolicies --all-namespaces --output=json
    extractors:
      - type: json
        name: items
        internal: true
        json:
          - '.items[] | {policy: .metadata.name, ingress: .spec.ingress}'

javascript:
  - code: |
        let policyData = JSON.parse(template.policy);
        if (!policyData.ingress || policyData.ingress.length === 0) {
          let result = `Network policy '${policyData.policy}' does not define any ingress rules.`;
          Export(result);
        }

    extractors:
      - type: dsl
        dsl:
          - response
# digest: 4a0a004730450220265aa21f7ef7f2b8fe96be393340482e13148421e00ace791bb7574b97afb1ea022100a477f1ddef5daa295b6dc550c30999aad3d96184cf9692a15eb78e9acf8a4984:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_k8s-network-ingress-rules-define-network-ingress-rules.yaml`](../../pocs/2025/2025_k8s-network-ingress-rules-define-network-ingress-rules.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/kubernetes/network-policies/k8s-network-ingress-rules.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.9.0
- https://kubernetes.io/docs/concepts/services-networking/network-policies/
- https://kubernetes.io/docs/concepts/services-networking/ingress/
- https://www.redhat.com/en/blog/guide-to-kubernetes-ingress-network-policies
- https://network-policy-api.sigs.k8s.io/reference/spec/
