---
title: 'k8s-root-container-admission: Minimize the admission of root containers'
cve: ''
severity: 高危
type: ''
vendor: ''
product: k8s
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/kubernetes/deployments/k8s-root-container-admission.yaml
biupoc_url: https://poc.biu.life/ti/xejRkYd7UkBuRzflLZPFWKjz2FygDSm3dOfzBgdevczFRzJ9MFDcZ54G7IHQ2YogfmFZsPGYGr5jyD7woQukjm1PKIu8J1Uew06aeunS0g
references:
- https://www.tenable.com/audits/items/CIS_Kubernetes_v1.9.0_Level_2_Master.audit:73a0903820633b444da6b1b89524703c
- https://hub.armosec.io/docs/c-0218
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/kubernetes-policies/kubernetes-policy-index/bc-k8s-22
- https://avd.aquasec.com/compliance/kubernetes/cis-kubernetes-benchmarks-v1.23-1.23/5.2.7/
- https://support.icompaas.com/support/solutions/articles/62000234712-minimize-the-admission-of-root-containers
- https://guides.spectralops.io/docs/d9_k8s_iam_27
- https://cloudanix.com/docs/gcp/audit/gcpkubernetesmisconfig/rules/gcp_minimize_admission_root_containers
- https://hub.prowler.com/check/core_minimize_root_containers_admission
- https://kubernetes.io/blog/2021/12/09/pod-security-admission-beta/
- https://medium.com/@sohail_saifi/the-kubernetes-admission-controller-that-prevents-bad-deployments-f8d49794d255
---

# k8s-root-container-admission: Minimize the admission of root containers

> 数据来源：[BiuPoC](https://poc.biu.life/ti/xejRkYd7UkBuRzflLZPFWKjz2FygDSm3dOfzBgdevczFRzJ9MFDcZ54G7IHQ2YogfmFZsPGYGr5jyD7woQukjm1PKIu8J1Uew06aeunS0g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：k8s
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checks if any Kubernetes Deployments admit containers that run as root, which can pose a significant security risk.

## PoC

```yaml
id: k8s-root-container-admission

info:
  name: Minimize the admission of root containers
  author: princechaddha
  severity: critical
  description: Checks if any Kubernetes Deployments admit containers that run as root, which can pose a significant security risk.
  impact: |
    Allowing containers to run as root can lead to privilege escalation and unauthorized access to host resources, significantly compromising the security of the cluster.
  remediation: |
    Configure security contexts for all pods to run containers with a non-root user. Use Pod Security Policies or OPA/Gatekeeper to enforce these configurations.
  reference:
    - https://kubernetes.io/docs/concepts/policy/pod-security-policy/#users-and-groups
  tags: cloud,devops,kubernetes,devsecops,deployments,k8s,k8s-cluster-security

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
        if (deployment.spec.template.spec.containers.some(container => container.securityContext && container.securityContext.runAsUser === null)) {
          let result = (`Deployment '${deployment.metadata.name}' in namespace '${deployment.metadata.namespace}' permits containers to run as root.`);
          Export(result);
        }

    extractors:
      - type: dsl
        dsl:
          - response
# digest: 4a0a0047304502205299c4220e84ac81f35481c96a849779a6cb30311ac8e35a9b50f3711ec6976302210088c44a7ad3975409e66a02ea174236f7caf672c2d232abe22d821fa4ee2ecc39:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_k8s-root-container-admission-minimize-the-admission-of-root-containers.yaml`](../../pocs/2025/2025_k8s-root-container-admission-minimize-the-admission-of-root-containers.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/kubernetes/deployments/k8s-root-container-admission.yaml
- https://www.tenable.com/audits/items/CIS_Kubernetes_v1.9.0_Level_2_Master.audit:73a0903820633b444da6b1b89524703c
- https://hub.armosec.io/docs/c-0218
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/kubernetes-policies/kubernetes-policy-index/bc-k8s-22
- https://avd.aquasec.com/compliance/kubernetes/cis-kubernetes-benchmarks-v1.23-1.23/5.2.7/
- https://support.icompaas.com/support/solutions/articles/62000234712-minimize-the-admission-of-root-containers
- https://guides.spectralops.io/docs/d9_k8s_iam_27
- https://cloudanix.com/docs/gcp/audit/gcpkubernetesmisconfig/rules/gcp_minimize_admission_root_containers
- https://hub.prowler.com/check/core_minimize_root_containers_admission
- https://kubernetes.io/blog/2021/12/09/pod-security-admission-beta/
- https://medium.com/@sohail_saifi/the-kubernetes-admission-controller-that-prevents-bad-deployments-f8d49794d255
