---
title: 'k8s-root-user-id: Pods run with root user ID'
cve: ''
severity: 低危
type: ''
vendor: ''
product: k8s
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/kubernetes/pods/k8s-root-user-id.yaml
biupoc_url: https://poc.biu.life/ti/Nh0nfSOyAzzTUSxqGAx1QL-Qq1P89XXnfzSqU1H0k2HxhJTifwnxDtpXW_rYKkvB34ZUhp6M067cPfJotuh2
references:
- https://projectdiscovery.io/blog/kubernetes
- https://github.com/projectdiscovery/nuclei-templates
- https://kubernetes.io/docs/tasks/configure-pod-container/security-context/
- https://dev.to/techworld_with_nana/run-pod-with-root-privileges-41n9
- https://stackoverflow.com/questions/42793382/exec-commands-on-kubernetes-pods-with-root-access
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.9.0
---

# k8s-root-user-id: Pods run with root user ID

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Nh0nfSOyAzzTUSxqGAx1QL-Qq1P89XXnfzSqU1H0k2HxhJTifwnxDtpXW_rYKkvB34ZUhp6M067cPfJotuh2) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：k8s
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checks for pods running with the user ID of the root user, increasing security risks.

## PoC

```yaml
id: k8s-root-user-id

info:
  name: Pods run with root user ID
  author: princechaddha
  severity: low
  description: Checks for pods running with the user ID of the root user, increasing security risks.
  impact: |
    Running pods with the root user ID can allow malicious entities to gain unnecessary privileges, leading to potential compromises in the Kubernetes environment.
  remediation: Configure pods to run with a non-root user ID by setting the 'securityContext' for each container and the pod itself.
  reference:
    - https://kubernetes.io/docs/tasks/configure-pod-container/security-context/
  tags: cloud,devops,kubernetes,devsecops,pods,k8s,k8s-cluster-security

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
          - '.items[] | {pod: .metadata.name, containers: .spec.containers}'

javascript:
  - code: |
        let podData = JSON.parse(template.pod);
        podData.containers.forEach(container => {
          if (container.securityContext && container.securityContext.runAsUser === 0) {
            let result = (`Container '${container.name}' in pod '${podData.pod}' is running with root user ID.`);
            Export(result);
          }
        });

    extractors:
      - type: dsl
        dsl:
          - response
# digest: 4a0a00473045022100b34e940621c720a8ca24adefbd72f704cab4e9aa13fedd11b2849547f066c767022005dfd7e4040a3172afaf3e29faedc22c20c342e72dd671f5e1621f2efe7e6797:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_k8s-root-user-id-pods-run-with-root-user-id.yaml`](../../pocs/2025/2025_k8s-root-user-id-pods-run-with-root-user-id.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/kubernetes/pods/k8s-root-user-id.yaml
- https://projectdiscovery.io/blog/kubernetes
- https://github.com/projectdiscovery/nuclei-templates
- https://kubernetes.io/docs/tasks/configure-pod-container/security-context/
- https://dev.to/techworld_with_nana/run-pod-with-root-privileges-41n9
- https://stackoverflow.com/questions/42793382/exec-commands-on-kubernetes-pods-with-root-access
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.9.0
