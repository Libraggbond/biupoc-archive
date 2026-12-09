---
title: 'k8s-host-ports-check: Host ports should not be used'
cve: ''
severity: 中危
type: ''
vendor: ''
product: k8s
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/kubernetes/deployments/k8s-host-ports-check.yaml
biupoc_url: https://poc.biu.life/ti/8AAWb2J-gVaPkRkQX3Ix5nn3HbP-w9dLGCc2T__p6eWz3m8AF0ako7VYaux4oF6xX-YlKHVNlhL2RKxzZIi-Mjbgx0ClIg
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.9.0
- https://open-policy-agent.github.io/gatekeeper-library/website/validation/host-network-ports
- https://github.com/SAP/jenkins-library/issues/558
- https://www.fairwinds.com/blog/tutorial-how-to-check-host-port-configuration
- https://github.com/openshift/origin/issues/11271
- https://www.azadvertizer.net/azpolicyadvertizer/82985f06-dc18-4a48-bc1c-b9f4f0098cfe.html
- https://lambda.mu/hostports_and_hostnetwork/
---

# k8s-host-ports-check: Host ports should not be used

> 数据来源：[BiuPoC](https://poc.biu.life/ti/8AAWb2J-gVaPkRkQX3Ix5nn3HbP-w9dLGCc2T__p6eWz3m8AF0ako7VYaux4oF6xX-YlKHVNlhL2RKxzZIi-Mjbgx0ClIg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：k8s
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checks Kubernetes Deployments to ensure they are not configured to use host ports, which can expose the host to potential security risks.

## PoC

```yaml
id: k8s-host-ports-check

info:
  name: Host ports should not be used
  author: princechaddha
  severity: medium
  description: Checks Kubernetes Deployments to ensure they are not configured to use host ports, which can expose the host to potential security risks.
  impact: |
    Using host ports can compromise the isolation between the host and the containers, increasing the risk of unauthorized access to host resources. This can lead to security breaches.
  remediation: |
    Avoid using host ports in Kubernetes Deployments. Use services or other networking mechanisms to expose container applications.
  reference:
    - https://kubernetes.io/docs/concepts/services-networking/service/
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
          - '.items[] | {name: .metadata.name, namespace: .metadata.namespace, containers: .spec.template.spec.containers}'

javascript:
  - code: |
        let deploymentData = JSON.parse(template.deployment);
        deploymentData.containers.forEach(container => {
          if (container.ports && container.ports.some(port => port.hostPort)) {
            let result = (`Deployment '${deploymentData.name}' in namespace '${deploymentData.namespace}' uses host ports.`);
            Export(result);
          }
        });

    extractors:
      - type: dsl
        dsl:
          - response
# digest: 490a0046304402202c71edff4b5b9cd6cef6f07cbd4420a429265debb788a378c9a715ec34fe32aa02205dcde3cc5ebb84dfe9be45554c68e086661ec9fb7f1de7a3e01bea7dfc904922:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_k8s-host-ports-check-host-ports-should-not-be-used.yaml`](../../pocs/2025/2025_k8s-host-ports-check-host-ports-should-not-be-used.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/kubernetes/deployments/k8s-host-ports-check.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.9.0
- https://open-policy-agent.github.io/gatekeeper-library/website/validation/host-network-ports
- https://github.com/SAP/jenkins-library/issues/558
- https://www.fairwinds.com/blog/tutorial-how-to-check-host-port-configuration
- https://github.com/openshift/origin/issues/11271
- https://www.azadvertizer.net/azpolicyadvertizer/82985f06-dc18-4a48-bc1c-b9f4f0098cfe.html
- https://lambda.mu/hostports_and_hostnetwork/
