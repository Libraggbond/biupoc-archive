---
title: 'k8s-privileged-containers: Privileged Containers Found in Deployments'
cve: ''
severity: 高危
type: ''
vendor: ''
product: kubernetes
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/kubernetes/deployments/k8s-privileged-container.yaml
biupoc_url: https://poc.biu.life/ti/wxcFsbmm7lO8XmJnVeip7koTPsw_DcrbzULSnDz3rSyKWkSXCOLaHxVknm4IekGMC30ZKF3no1bfefwg0iaaU_OvjVrG13kci_uS1Ztq
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.9.0
- https://k8s-issues.purutuladhar.com/scenario/262
- https://kubernetes.io/docs/tasks/configure-pod-container/security-context/
- https://www.sysdig.com/learn-cloud-native/security-contexts
- https://www.cncf.io/blog/2020/10/16/hack-my-mis-configured-kubernetes-privileged-pods/
- https://securitylabs.datadoghq.com/cloud-security-atlas/vulnerabilities/use-of-privileged-containers/
- https://www.wiz.io/academy/container-security/kubernetes-security-context-best-practices
- https://github.com/projectdiscovery/nuclei-templates
---

# k8s-privileged-containers: Privileged Containers Found in Deployments

> 数据来源：[BiuPoC](https://poc.biu.life/ti/wxcFsbmm7lO8XmJnVeip7koTPsw_DcrbzULSnDz3rSyKWkSXCOLaHxVknm4IekGMC30ZKF3no1bfefwg0iaaU_OvjVrG13kci_uS1Ztq) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：kubernetes
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checks for containers running in privileged mode within Kubernetes Deployments, and now also checks for user privileges and privilege escalation settings.

## PoC

```yaml
id: k8s-privileged-containers

info:
  name: Privileged Containers Found in Deployments
  author: princechaddha
  severity: critical
  description: Checks for containers running in privileged mode within Kubernetes Deployments, and now also checks for user privileges and privilege escalation settings.
  impact: |
    Running containers in privileged mode, as the root user, or with privilege escalation enabled can grant them access to host resources and could lead to security breaches if the container is compromised.
  remediation: |
    Ensure that no container in Kubernetes Deployments runs in privileged mode, as the root user, or with privilege escalation enabled. Modify the security context for each container to set `privileged: false`, `runAsUser` appropriately, and `allowPrivilegeEscalation: false`.
  reference:
    - https://kubernetes.io/docs/concepts/policy/pod-security-policy/#privileged
  tags: cloud,devops,kubernetes,k8s,devsecops,deployments,k8s-cluster-security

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
        for (let container of deployment.spec.template.spec.containers) {
          let sc = container.securityContext || {};
          if (sc.privileged || sc.runAsUser < 1000 || sc.allowPrivilegeEscalation) {
            let result = (`Deployment '${deployment.metadata.name}' in namespace '${deployment.metadata.namespace}' is running container '${container.name}' with insecure settings: Privileged=${sc.privileged}, runAsUser=${sc.runAsUser}, allowPrivilegeEscalation=${sc.allowPrivilegeEscalation}.`);
            Export(result);
            break;
          }
        }

    extractors:
      - type: dsl
        dsl:
          - response
# digest: 490a004630440220225ca4833ee02699924cd4b14c160746d8717d9637e8e0b2197f0379312e4096022077a7db5fa6739c6d78bf4af6c4af78767473413149104500910bfab4ce3fdc57:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_k8s-privileged-containers-privileged-containers-found-in-deployments.yaml`](../../pocs/2025/2025_k8s-privileged-containers-privileged-containers-found-in-deployments.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/kubernetes/deployments/k8s-privileged-container.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.9.0
- https://k8s-issues.purutuladhar.com/scenario/262
- https://kubernetes.io/docs/tasks/configure-pod-container/security-context/
- https://www.sysdig.com/learn-cloud-native/security-contexts
- https://www.cncf.io/blog/2020/10/16/hack-my-mis-configured-kubernetes-privileged-pods/
- https://securitylabs.datadoghq.com/cloud-security-atlas/vulnerabilities/use-of-privileged-containers/
- https://www.wiz.io/academy/container-security/kubernetes-security-context-best-practices
- https://github.com/projectdiscovery/nuclei-templates
