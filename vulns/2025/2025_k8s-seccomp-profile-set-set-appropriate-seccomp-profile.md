---
title: 'k8s-seccomp-profile-set: Set appropriate seccomp profile'
cve: ''
severity: 中危
type: ''
vendor: ''
product: k8s
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/kubernetes/deployments/k8s-seccomp-profile-set.yaml
biupoc_url: https://poc.biu.life/ti/zRQIW95CM4U9JZzrhTENrXKKrQ2l-L8lxOcCiMRGRTDj8TjzIr7nqLlYk26sWWBvaly5KNDdoOLI6zAu99nOL0xKaQ
references:
- https://projectdiscovery.io/blog/kubernetes
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.9.0
- https://kubernetes.io/docs/tutorials/security/seccomp/
- https://kubernetes.io/docs/reference/node/seccomp/
- https://www.4armed.com/blog/kubernetes-seccomp/
- https://medium.com/@LachlanEvenson/managing-kubernetes-seccomp-profiles-with-security-profiles-operator-c768cff58b0
- https://devopscube.com/seccomp-in-kubernetes/
- https://martinheinz.dev/blog/41
- https://oneuptime.com/blog/post/2026-02-09-custom-seccomp-profiles-kubernetes/view
---

# k8s-seccomp-profile-set: Set appropriate seccomp profile

> 数据来源：[BiuPoC](https://poc.biu.life/ti/zRQIW95CM4U9JZzrhTENrXKKrQ2l-L8lxOcCiMRGRTDj8TjzIr7nqLlYk26sWWBvaly5KNDdoOLI6zAu99nOL0xKaQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：k8s
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checks if the seccomp profile is set to docker/default or runtime/default in Kubernetes Deployments.

## PoC

```yaml
id: k8s-seccomp-profile-set

info:
  name: Set appropriate seccomp profile
  author: princechaddha
  severity: medium
  description: Checks if the seccomp profile is set to docker/default or runtime/default in Kubernetes Deployments.
  impact: |
    Using a default seccomp profile helps in reducing the attack surface of the container by limiting the syscalls containers can make, which can prevent certain types of exploits.
  remediation: |
    Ensure that all containers in Kubernetes Deployments have a seccomp profile of docker/default or runtime/default set in their security contexts.
  reference:
    - https://kubernetes.io/docs/tutorials/clusters/seccomp/
  tags: cloud,devops,kubernetes,devsecops,containers,k8s,k8s-cluster-security

flow: |
  code(1);
  for (let deployment of template.items) {
    set("deployment", deployment)
    javascript(1);
  }

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: kubectl get deployments --all-namespaces --output=json
    extractors:
      - type: json
        name: items
        internal: true
        json:
          - '.items[]'

javascript:
  - code: |
        deployment = JSON.parse(template.deployment);
        deployment.spec.template.spec.containers.forEach(container => {
          if (container.securityContext && container.securityContext.seccompProfile &&
              (container.securityContext.seccompProfile.type === 'RuntimeDefault' || container.securityContext.seccompProfile.type === 'DockerDefault')) {
            // No action needed, configured properly
          } else {
            let result = (`Deployment '${deployment.metadata.name}' in namespace '${deployment.metadata.namespace}' does not have an appropriate seccomp profile set.`);
            Export(result);
          }
        });

    extractors:
      - type: dsl
        dsl:
          - response
# digest: 490a00463044022028242b10cadcfd8aa9200c72697dbc567951f08471ded70cf072bb76184f2c15022013bde40989c5a37d33e0060047e74ed85802b28e9f7dfc6ca791e8d7fce2c3c5:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_k8s-seccomp-profile-set-set-appropriate-seccomp-profile.yaml`](../../pocs/2025/2025_k8s-seccomp-profile-set-set-appropriate-seccomp-profile.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/kubernetes/deployments/k8s-seccomp-profile-set.yaml
- https://projectdiscovery.io/blog/kubernetes
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.9.0
- https://kubernetes.io/docs/tutorials/security/seccomp/
- https://kubernetes.io/docs/reference/node/seccomp/
- https://www.4armed.com/blog/kubernetes-seccomp/
- https://medium.com/@LachlanEvenson/managing-kubernetes-seccomp-profiles-with-security-profiles-operator-c768cff58b0
- https://devopscube.com/seccomp-in-kubernetes/
- https://martinheinz.dev/blog/41
- https://oneuptime.com/blog/post/2026-02-09-custom-seccomp-profiles-kubernetes/view
