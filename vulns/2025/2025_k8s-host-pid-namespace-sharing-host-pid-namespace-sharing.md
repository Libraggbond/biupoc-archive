---
title: 'k8s-host-pid-namespace-sharing: Host PID Namespace Sharing'
cve: ''
severity: 高危
type: ''
vendor: ''
product: k8s
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/kubernetes/pods/k8s-host-pid-namespace-sharing.yaml
biupoc_url: https://poc.biu.life/ti/z3iaSxW2sUUn9XsMVVpsJmHB7iLmhJzLFGrzS_6fsCNTkjHcTuJVETM7DQvGKX-3Z2rwDfLUbz-bQFZIzDZbJHGLIoCKGQ
references:
- https://kubernetes.io/docs/tasks/configure-pod-container/share-process-namespace/
- https://hub.datree.io/built-in-rules/prevent-using-host-pid
- https://grahamhelton.com/blog/kubernetes-namespaces-and-caps
- https://0xn3va.gitbook.io/cheat-sheets/container/escaping/pid-namespace-sharing
- https://open-policy-agent.github.io/gatekeeper-library/website/validation/host-namespaces/
- https://medium.com/@chrispisano/limiting-pod-privileges-hostpid-57ce07b05896
- https://kubesec.io/basics/spec-hostpid/
- https://github.com/projectdiscovery/nuclei-templates
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/kubernetes-policies/kubernetes-policy-index/bc-k8s-1
- https://www.elastic.co/guide/en/security/8.19/kubernetes-pod-created-with-hostpid.html
---

# k8s-host-pid-namespace-sharing: Host PID Namespace Sharing

> 数据来源：[BiuPoC](https://poc.biu.life/ti/z3iaSxW2sUUn9XsMVVpsJmHB7iLmhJzLFGrzS_6fsCNTkjHcTuJVETM7DQvGKX-3Z2rwDfLUbz-bQFZIzDZbJHGLIoCKGQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：k8s
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checks if containers in Kubernetes pods share the host's process ID namespace, which can pose a security risk.

## PoC

```yaml
id: k8s-host-pid-namespace-sharing

info:
  name: Host PID Namespace Sharing
  author: princechaddha
  severity: critical
  description: Checks if containers in Kubernetes pods share the host's process ID namespace, which can pose a security risk.
  impact: |
    Sharing the host's PID namespace allows processes within the pod to view all of the processes on the host, potentially leading to privilege escalation and other security vulnerabilities.
  remediation: |
    Ensure that the 'hostPID' field is set to 'false' in Kubernetes Pod specifications to prevent containers from sharing the host's PID namespace.
  reference:
    - https://kubernetes.io/docs/concepts/policy/pod-security-policy/#host-namespaces
  tags: cloud,devops,kubernetes,k8s,devsecops,pods,k8s-cluster-security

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
        if (pod.spec.hostPID) {
          let result = (`Pod '${pod.metadata.name}' in namespace '${pod.metadata.namespace}' is sharing the host's PID namespace.`);
          Export(result);
        }
    extractors:
      - type: dsl
        dsl:
          - response
# digest: 490a004630440220132cec00e11e6e75b6861b85596700ee6649387258a67748eebecae1f43e343502206eb8e71a719d664fe8b67f0a04ba54067e665edd329c8ccd19e53b6feaad3392:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_k8s-host-pid-namespace-sharing-host-pid-namespace-sharing.yaml`](../../pocs/2025/2025_k8s-host-pid-namespace-sharing-host-pid-namespace-sharing.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/kubernetes/pods/k8s-host-pid-namespace-sharing.yaml
- https://kubernetes.io/docs/tasks/configure-pod-container/share-process-namespace/
- https://hub.datree.io/built-in-rules/prevent-using-host-pid
- https://grahamhelton.com/blog/kubernetes-namespaces-and-caps
- https://0xn3va.gitbook.io/cheat-sheets/container/escaping/pid-namespace-sharing
- https://open-policy-agent.github.io/gatekeeper-library/website/validation/host-namespaces/
- https://medium.com/@chrispisano/limiting-pod-privileges-hostpid-57ce07b05896
- https://kubesec.io/basics/spec-hostpid/
- https://github.com/projectdiscovery/nuclei-templates
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/kubernetes-policies/kubernetes-policy-index/bc-k8s-1
- https://www.elastic.co/guide/en/security/8.19/kubernetes-pod-created-with-hostpid.html
