---
title: 'k8s-containers-share-host-ipc: Containers sharing host IPC namespace'
cve: ''
severity: 高危
type: ''
vendor: ''
product: k8s containers
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/kubernetes/pods/k8s-containers-share-host-ipc.yaml
biupoc_url: https://poc.biu.life/ti/tPZmQDhn7Sp0ab1lckQTsdz88NQAaRs0AF03PX3K0QsZUyN2ExsHGgK1iyCP5ZN8UoF-uAILWEz0TL7YSgXTPLzlD5uilb5VihEnemSEAfA
references:
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/kubernetes-policies/kubernetes-policy-index/bc-k8s-17
- https://www.fairwinds.com/blog/kubernetes-basics-tutorial-host-ipc-should-not-be-configured
- https://docs.datadoghq.com/security/code_security/iac_security/iac_rules/k8s/shared_host_ipc_namespace/
- https://kubernetes.io/docs/tasks/configure-pod-container/share-process-namespace/
- https://serverfault.com/questions/1054724/ipc-between-multiple-pods-on-same-kubernetes-node
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/kubernetes-policies/kubernetes-policy-index/bc-k8s-3
- https://www.azadvertizer.net/azpolicyadvertizer/47a1ee2f-2a2a-4576-bf2a-e0e36709c2b8.html
- https://open-policy-agent.github.io/gatekeeper-library/website/validation/host-namespaces/
- https://www.elastic.co/guide/en/security/8.19/kubernetes-pod-created-with-hostipc.html
- https://github.com/kajogo777/kubernetes-misconfigured
---

# k8s-containers-share-host-ipc: Containers sharing host IPC namespace

> 数据来源：[BiuPoC](https://poc.biu.life/ti/tPZmQDhn7Sp0ab1lckQTsdz88NQAaRs0AF03PX3K0QsZUyN2ExsHGgK1iyCP5ZN8UoF-uAILWEz0TL7YSgXTPLzlD5uilb5VihEnemSEAfA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：k8s containers
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checks if any containers in Kubernetes Pods are configured to share the host's IPC namespace, which can lead to security risks.

## PoC

```yaml
id: k8s-containers-share-host-ipc

info:
  name: Containers sharing host IPC namespace
  author: princechaddha
  severity: critical
  description: Checks if any containers in Kubernetes Pods are configured to share the host's IPC namespace, which can lead to security risks.
  impact: |
    Sharing the host's IPC namespace allows containers to access data across all containers on the same host, posing potential security risks.
  remediation: Ensure that no container in Kubernetes Pods is set to share the host IPC namespace. Configure 'spec.hostIPC' to 'false' for all pods to isolate IPC namespaces.
  reference:
    - https://kubernetes.io/docs/tasks/configure-pod-container/security-context/
  tags: cloud,devops,kubernetes,k8s,devsecops,pods,k8s-cluster-security

flow: |
  code(1);
  for (let pod of template.items) {
    set("pod",pod)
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
        if (pod.spec.hostIPC) {
          let result = (`Pod '${pod.metadata.name}' in namespace '${pod.metadata.namespace}' is configured to share the host IPC namespace.`);
          Export(result);
        }

    extractors:
      - type: dsl
        dsl:
          - response
# digest: 490a004630440220361ccd360a68d3f8093e01da417aebc5fa2be00cf4c7d0599440de3e1586dd070220604934ea743e4ebcff16171fec6abdf192eb57ebca62df944676ef1a1fa6bd71:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_k8s-containers-share-host-ipc-containers-sharing-host-ipc-namespace.yaml`](../../pocs/2025/2025_k8s-containers-share-host-ipc-containers-sharing-host-ipc-namespace.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/kubernetes/pods/k8s-containers-share-host-ipc.yaml
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/kubernetes-policies/kubernetes-policy-index/bc-k8s-17
- https://www.fairwinds.com/blog/kubernetes-basics-tutorial-host-ipc-should-not-be-configured
- https://docs.datadoghq.com/security/code_security/iac_security/iac_rules/k8s/shared_host_ipc_namespace/
- https://kubernetes.io/docs/tasks/configure-pod-container/share-process-namespace/
- https://serverfault.com/questions/1054724/ipc-between-multiple-pods-on-same-kubernetes-node
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/kubernetes-policies/kubernetes-policy-index/bc-k8s-3
- https://www.azadvertizer.net/azpolicyadvertizer/47a1ee2f-2a2a-4576-bf2a-e0e36709c2b8.html
- https://open-policy-agent.github.io/gatekeeper-library/website/validation/host-namespaces/
- https://www.elastic.co/guide/en/security/8.19/kubernetes-pod-created-with-hostipc.html
- https://github.com/kajogo777/kubernetes-misconfigured
