---
title: 'k8s-missing-network-policies: Check for Missing Network Policies in Kubernetes'
cve: ''
severity: 中危
type: ''
vendor: ''
product: k8s
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/kubernetes/network-policies/k8s-missing-network-policies.yaml
biupoc_url: https://poc.biu.life/ti/gg8yziLwjf0CNCb60csC0pCcoqVnyM_AeHVdglLIFVqNEkRZkkvi-vYuAdvKcrXttGHmZv-PgUkQ_SvuU0P6ipVgQqqy5cyIz-AokgtXpavfcvSdNcY8RA
references:
- https://kubernetes.io/docs/concepts/services-networking/network-policies/
- https://oneuptime.com/blog/post/2026-02-09-network-policy-blocking-traffic/view
- https://faun.pub/debugging-networkpolicy-part-1-249921cdba37
- https://stackoverflow.com/questions/54827386/how-to-check-if-network-policy-have-been-applied-to-pod
- https://docs.aws.amazon.com/eks/latest/userguide/network-policies-troubleshooting.html
- https://medium.com/@vinoji2005/day-13-kubernetes-network-policies-78337eb42ebc
- https://www.tigera.io/blog/deep-dive/what-you-cant-do-with-kubernetes-network-policies-unless-you-use-calico-the-ability-to-explicitly-deny-policies/
- https://pauldally.medium.com/debugging-networkpolicy-part-2-2d5c42d8465c
- https://slickfinch.com/blog/diagnose-network-policy-issues-kubernetes-cluster/
- https://www.plural.sh/blog/kubernetes-network-policy-security/
---

# k8s-missing-network-policies: Check for Missing Network Policies in Kubernetes

> 数据来源：[BiuPoC](https://poc.biu.life/ti/gg8yziLwjf0CNCb60csC0pCcoqVnyM_AeHVdglLIFVqNEkRZkkvi-vYuAdvKcrXttGHmZv-PgUkQ_SvuU0P6ipVgQqqy5cyIz-AokgtXpavfcvSdNcY8RA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：k8s
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checks if any network policies are defined across all namespaces in the Kubernetes cluster.

## PoC

```yaml
id: k8s-missing-network-policies

info:
  name: Check for Missing Network Policies in Kubernetes
  author: princechaddha
  severity: medium
  description: |
    Checks if any network policies are defined across all namespaces in the Kubernetes cluster.
  impact: |
    Not having network policies in place can expose namespaces to potential security risks by allowing unrestricted network traffic.
  remediation: |
    Define and apply network policies to manage ingress and egress traffic within namespaces effectively. Use `kubectl apply -f <network-policy-file.yaml>` to enforce network boundaries.
  reference:
    - https://kubernetes.io/docs/concepts/services-networking/network-policies/
  tags: cloud,devops,kubernetes,devsecops,k8s,k8s-cluster-security

self-contained: true

code:
  - engine:
      - sh
      - bash
    source: kubectl get networkpolicies -A

    matchers:
      - type: word
        part: stderr
        words:
          - 'No resources found'

    extractors:
      - type: dsl
        dsl:
          - "No Network Policies found"
# digest: 4a0a00473045022100a454dc52b9d885d9b4283bc85035b168887916312ece9e4e57cf9bb8ca8cf86e02200e256c353de692f3939cba7d24e4a00f3f8d01a5340829aaa3a1d7367bca344d:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_k8s-missing-network-policies-check-for-missing-network-policies-in-kubernetes.yaml`](../../pocs/2025/2025_k8s-missing-network-policies-check-for-missing-network-policies-in-kubernetes.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/kubernetes/network-policies/k8s-missing-network-policies.yaml
- https://kubernetes.io/docs/concepts/services-networking/network-policies/
- https://oneuptime.com/blog/post/2026-02-09-network-policy-blocking-traffic/view
- https://faun.pub/debugging-networkpolicy-part-1-249921cdba37
- https://stackoverflow.com/questions/54827386/how-to-check-if-network-policy-have-been-applied-to-pod
- https://docs.aws.amazon.com/eks/latest/userguide/network-policies-troubleshooting.html
- https://medium.com/@vinoji2005/day-13-kubernetes-network-policies-78337eb42ebc
- https://www.tigera.io/blog/deep-dive/what-you-cant-do-with-kubernetes-network-policies-unless-you-use-calico-the-ability-to-explicitly-deny-policies/
- https://pauldally.medium.com/debugging-networkpolicy-part-2-2d5c42d8465c
- https://slickfinch.com/blog/diagnose-network-policy-issues-kubernetes-cluster/
- https://www.plural.sh/blog/kubernetes-network-policy-security/
