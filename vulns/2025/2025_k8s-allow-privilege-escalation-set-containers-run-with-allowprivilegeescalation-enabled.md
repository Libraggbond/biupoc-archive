---
title: 'k8s-allow-privilege-escalation-set: Containers run with allowPrivilegeEscalation enabled'
cve: ''
severity: 高危
type: ''
vendor: ''
product: k8s-allow-privilege-escalation-set
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/kubernetes/pods/k8s-allow-privilege-escalation-set.yaml
biupoc_url: https://poc.biu.life/ti/zkAra5PZ5HqE6zoFZL9Ex4OSYB6StGNkv7FHBICp9KWdgZhwZwQJPG3yav1c0cufjtaojODWBqzSZHJzbU6ZRd9ARqUSOOpeAHGAA04sll1G9CV33D5-6NeS1WAFjQ
references:
- https://kubernetes.io/docs/tasks/configure-pod-container/security-context/
- https://blog.christophetd.fr/stop-worrying-about-allowprivilegeescalation/
- https://medium.com/pareture/how-allowprivilegeescalation-works-in-kubernetes-ce696494f87b
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/kubernetes-policies/kubernetes-policy-index/ensure-containers-do-not-run-with-allowprivilegeescalation
- https://www.dynatrace.com/news/blog/kubernetes-security-best-practices-security-context/
- https://oneuptime.com/blog/post/2026-02-09-prevent-privilege-escalation-kubernetes/view
- https://medium.com/kernel-space/allowprivilegeescalation-false-the-kubernetes-security-flag-with-a-hidden-catch-e81292a0f43c
- https://open-policy-agent.github.io/gatekeeper-library/website/validation/allow-privilege-escalation/
- https://hub.armosec.io/docs/c-0217
---

# k8s-allow-privilege-escalation-set: Containers run with allowPrivilegeEscalation enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/zkAra5PZ5HqE6zoFZL9Ex4OSYB6StGNkv7FHBICp9KWdgZhwZwQJPG3yav1c0cufjtaojODWBqzSZHJzbU6ZRd9ARqUSOOpeAHGAA04sll1G9CV33D5-6NeS1WAFjQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：k8s-allow-privilege-escalation-set
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checks for containers running with the allowPrivilegeEscalation flag enabled, which can increase security risks by allowing privileges to be escalated

## PoC

```yaml
id: k8s-allow-privilege-escalation-set

info:
  name: Containers run with allowPrivilegeEscalation enabled
  author: princechaddha
  severity: critical
  description: Checks for containers running with the allowPrivilegeEscalation flag enabled, which can increase security risks by allowing privileges to be escalated
  impact: |
    Enabling allowPrivilegeEscalation in container deployments can result in elevated privileges, potentially allowing attackers to gain further access to host resources. This poses significant security risks.
  remediation: Ensure that the allowPrivilegeEscalation flag is set to false in all container configurations to minimize security risks
  reference:
    - https://kubernetes.io/docs/tasks/configure-pod-container/security-context/
  tags: cloud,devops,kubernetes,security,devsecops,containers,k8s,k8s-cluster-security

flow: |
  code(1);
  for (let container of template.items) {
    set("container", container)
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
          - '.items[] | {pod: .metadata.name, containers: .spec.containers}'

javascript:
  - code: |
        let podData = JSON.parse(template.container);
        podData.containers.forEach(container => {
          if (container.securityContext && container.securityContext.allowPrivilegeEscalation === true) {
            let result = (`Container '${container.name}' in pod '${podData.pod}' running with allowPrivilegeEscalation enabled.`);
            Export(result);
          }
        });


    extractors:
      - type: dsl
        dsl:
          - response
# digest: 4a0a0047304502202a429cde4b8fa211681a05274c7f415478742d7759267a1f68169a7e385a7759022100818f20a09ec427a2a2befa5528f3075acc4abae50aef7a0ae372cee4bcf10e8f:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_k8s-allow-privilege-escalation-set-containers-run-with-allowprivilegeescalation-enabled.yaml`](../../pocs/2025/2025_k8s-allow-privilege-escalation-set-containers-run-with-allowprivilegeescalation-enabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/kubernetes/pods/k8s-allow-privilege-escalation-set.yaml
- https://kubernetes.io/docs/tasks/configure-pod-container/security-context/
- https://blog.christophetd.fr/stop-worrying-about-allowprivilegeescalation/
- https://medium.com/pareture/how-allowprivilegeescalation-works-in-kubernetes-ce696494f87b
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/kubernetes-policies/kubernetes-policy-index/ensure-containers-do-not-run-with-allowprivilegeescalation
- https://www.dynatrace.com/news/blog/kubernetes-security-best-practices-security-context/
- https://oneuptime.com/blog/post/2026-02-09-prevent-privilege-escalation-kubernetes/view
- https://medium.com/kernel-space/allowprivilegeescalation-false-the-kubernetes-security-flag-with-a-hidden-catch-e81292a0f43c
- https://open-policy-agent.github.io/gatekeeper-library/website/validation/allow-privilege-escalation/
- https://hub.armosec.io/docs/c-0217
