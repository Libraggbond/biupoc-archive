---
title: 'k8s-netpol-egress-rules: Network policies define egress rules'
cve: ''
severity: 中危
type: ''
vendor: ''
product: k8s netpol egress rules
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/kubernetes/network-policies/k8s-netpol-egress-rules.yaml
biupoc_url: https://poc.biu.life/ti/f5QlsrdDQN8gWEZXA0xPAAT-DUDWwyijVLfeFVR0IoOzU1ail5izA2H2Rtng7ArDvqS8qgEfamtPDeX222nqYw2plZVAFmX6TxMxcYk
references:
- https://kubernetes.io/docs/concepts/services-networking/network-policies/
- https://www.redhat.com/en/blog/guide-to-kubernetes-egress-network-policies
- https://www.solo.io/topics/istio/kubernetes-egress
- https://docs.tigera.io/calico/latest/network-policy/get-started/kubernetes-policy/kubernetes-network-policy
- https://yuminlee2.medium.com/kubernetes-network-policies-a93c2f588e31
- https://spacelift.io/blog/kubernetes-network-policy
- https://sourcehawk.medium.com/kubernetes-native-fqdn-based-egress-network-policies-cc44105ad138
- https://oneuptime.com/blog/post/2026-02-02-kubernetes-egress-network-policies/view
- https://www.linkedin.com/pulse/networkpolicy-kubernetes-ingress-egress-christopher-adamson-xqcuc
- https://docs.aws.amazon.com/eks/latest/userguide/cni-network-policy.html
- https://github.com/ahmetb/kubernetes-network-policy-recipes/blob/master/14-deny-external-egress-traffic.md
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.9.0
---

# k8s-netpol-egress-rules: Network policies define egress rules

> 数据来源：[BiuPoC](https://poc.biu.life/ti/f5QlsrdDQN8gWEZXA0xPAAT-DUDWwyijVLfeFVR0IoOzU1ail5izA2H2Rtng7ArDvqS8qgEfamtPDeX222nqYw2plZVAFmX6TxMxcYk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：k8s netpol egress rules
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checks for network policies in Kubernetes that do not define egress rules, which can leave the network exposed to external threats.

## PoC

```yaml
id: k8s-netpol-egress-rules

info:
  name: Network policies define egress rules
  author: princechaddha
  severity: medium
  description: Checks for network policies in Kubernetes that do not define egress rules, which can leave the network exposed to external threats.
  impact: |
    Lack of egress rules in network policies can result in unrestricted outbound network traffic, which may allow data exfiltration or unauthorized access to external services.
  remediation: Define egress rules in all network policies to control outbound traffic from your Kubernetes pods, thereby reducing security risks.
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
    source: kubectl get networkpolicies --all-namespaces --output=json
    extractors:
      - type: json
        name: items
        internal: true
        json:
          - '.items[] | {policy: .metadata.name, egress: .spec.egress}'

javascript:
  - code: |
        let policyData = JSON.parse(template.policy);
        if (!policyData.egress || policyData.egress.length === 0) {
          let result = (`Network policy '${policyData.policy}' does not define egress rules.`);
          Export(result);
        }

    extractors:
      - type: dsl
        dsl:
          - response
# digest: 4b0a00483046022100f5b66ad83993ac53d96b185fe084956da4f39a3e8eaa67a860d924d34deb96a1022100f5aa41c75f483a4f13165022510835005277bbe223f96774b2740be52a106cc8:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_k8s-netpol-egress-rules-network-policies-define-egress-rules.yaml`](../../pocs/2025/2025_k8s-netpol-egress-rules-network-policies-define-egress-rules.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/kubernetes/network-policies/k8s-netpol-egress-rules.yaml
- https://kubernetes.io/docs/concepts/services-networking/network-policies/
- https://www.redhat.com/en/blog/guide-to-kubernetes-egress-network-policies
- https://www.solo.io/topics/istio/kubernetes-egress
- https://docs.tigera.io/calico/latest/network-policy/get-started/kubernetes-policy/kubernetes-network-policy
- https://yuminlee2.medium.com/kubernetes-network-policies-a93c2f588e31
- https://spacelift.io/blog/kubernetes-network-policy
- https://sourcehawk.medium.com/kubernetes-native-fqdn-based-egress-network-policies-cc44105ad138
- https://oneuptime.com/blog/post/2026-02-02-kubernetes-egress-network-policies/view
- https://www.linkedin.com/pulse/networkpolicy-kubernetes-ingress-egress-christopher-adamson-xqcuc
- https://docs.aws.amazon.com/eks/latest/userguide/cni-network-policy.html
- https://github.com/ahmetb/kubernetes-network-policy-recipes/blob/master/14-deny-external-egress-traffic.md
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.9.0
