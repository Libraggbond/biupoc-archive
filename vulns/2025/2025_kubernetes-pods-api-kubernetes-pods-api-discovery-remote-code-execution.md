---
title: 'kubernetes-pods-api: Kubernetes Pods - API Discovery & Remote Code Execution'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Kubernetes Pods
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/kubernetes/kubernetes-pods-api.yaml
biupoc_url: https://poc.biu.life/ti/UQN8267PgQF2aE2kwpDrZIBqkxLkIjMwbQQYdFJ3MVtYd9_bkwFjLZ2YcffKdUFcYUHfqQdjS3Dy0OhJdSLNCPTloRwBqkdpNlpMPOW-YPGWG67e9eS8Do8vFw
references:
- https://www.scribd.com/document/750003702/nykaa
- https://grahamhelton.com/blog/nodes-proxy-rce
- https://docs-cortex.paloaltonetworks.com/r/Cortex-XDR/Cortex-XDR-Analytics-Alert-Reference-by-data-source/Remote-code-execution-into-Kubernetes-Pod
- https://kubernetes.io/docs/reference/generated/kubernetes-api/v1.30/
- https://stackoverflow.com/questions/34373472/how-to-execute-command-in-a-pod-kubernetes-using-api
- https://www.aquasec.com/blog/kubernetes-exposed-exploiting-the-kubelet-api/
- https://kubernetes.io/docs/tasks/administer-cluster/access-cluster-api/
- https://kubernetes.io/docs/concepts/workloads/pods/
- https://github.com/kubernetes/api
---

# kubernetes-pods-api: Kubernetes Pods - API Discovery & Remote Code Execution

> 数据来源：[BiuPoC](https://poc.biu.life/ti/UQN8267PgQF2aE2kwpDrZIBqkxLkIjMwbQQYdFJ3MVtYd9_bkwFjLZ2YcffKdUFcYUHfqQdjS3Dy0OhJdSLNCPTloRwBqkdpNlpMPOW-YPGWG67e9eS8Do8vFw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Kubernetes Pods
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

A Kubernetes Pods API was discovered. When the service port is available, unauthenticated users can execute commands inside the container.

## PoC

```yaml
id: kubernetes-pods-api

info:
  name: Kubernetes Pods - API Discovery & Remote Code Execution
  author: ilovebinbash,geeknik,0xtavian
  severity: critical
  description: A Kubernetes Pods API was discovered. When the service port is available, unauthenticated users can execute commands inside the container.
  reference:
    - https://github.com/officialhocc/Kubernetes-Kubelet-RCE
    - https://blog.binaryedge.io/2018/12/06/kubernetes-being-hijacked-worldwide/
  metadata:
    max-request: 2
  tags: k8,unauth,kubernetes,devops,misconfig,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/pods'
      - '{{BaseURL}}/api/v1/pods'

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "apiVersion"

      - type: word
        words:
          - "application/json"
        part: header

      - type: status
        status:
          - 200
# digest: 490a0046304402200d55d7a16c688159ec9769df4b49488fbb2d7a71d41543582fa45e75e6aef08702206491d6104cc1a2d1516c11a22d332da7e5a44ca049f5991f9d58ed5378084e51:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_kubernetes-pods-api-kubernetes-pods-api-discovery-remote-code-execution.yaml`](../../pocs/2025/2025_kubernetes-pods-api-kubernetes-pods-api-discovery-remote-code-execution.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/kubernetes/kubernetes-pods-api.yaml
- https://www.scribd.com/document/750003702/nykaa
- https://grahamhelton.com/blog/nodes-proxy-rce
- https://docs-cortex.paloaltonetworks.com/r/Cortex-XDR/Cortex-XDR-Analytics-Alert-Reference-by-data-source/Remote-code-execution-into-Kubernetes-Pod
- https://kubernetes.io/docs/reference/generated/kubernetes-api/v1.30/
- https://stackoverflow.com/questions/34373472/how-to-execute-command-in-a-pod-kubernetes-using-api
- https://www.aquasec.com/blog/kubernetes-exposed-exploiting-the-kubelet-api/
- https://kubernetes.io/docs/tasks/administer-cluster/access-cluster-api/
- https://kubernetes.io/docs/concepts/workloads/pods/
- https://github.com/kubernetes/api
