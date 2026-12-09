---
title: 'minimize-added-capabilities: Minimize container added capabilities'
cve: ''
severity: 高危
type: ''
vendor: ''
product: minimize-added-capabilities
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/kubernetes/deployments/k8s-minimize-added-capabilities.yaml
biupoc_url: https://poc.biu.life/ti/rN5YTcBTiUc-yFS4E-Avhyzh75nbjP0R2QrfVmehzyxpRl7-INbRmoZL8l8qC2b4te7LXi16rLM0AdT0AFEfUDRXbeiWhaxv
references:
- https://hub.armosec.io/docs/c-0200
- https://www.tenable.com/audits/items/CIS_RedHat_OpenShift_Container_Platform_4_v1.3.0_L1.audit:a6461164711511708966362cd0802295
- https://www.redhat.com/en/blog/container-tidbits-adding-capabilities-container
- https://oneuptime.com/blog/post/2026-02-09-linux-capabilities-minimal-privileges/view
- https://www.cybereason.com/blog/container-escape-all-you-need-is-cap-capabilities
- https://dev.to/hexshift/restricting-container-capabilities-reducing-the-kernel-attack-surface-in-docker-5952
- https://www.azadvertizer.net/azpolicyadvertizer/c26596ff-4d70-4e6a-9a30-c2506bd2f80c.html
- https://securitylabs.datadoghq.com/articles/container-security-fundamentals-part-3/
- https://github.com/equinor/radix-platform/issues/992
---

# minimize-added-capabilities: Minimize container added capabilities

> 数据来源：[BiuPoC](https://poc.biu.life/ti/rN5YTcBTiUc-yFS4E-Avhyzh75nbjP0R2QrfVmehzyxpRl7-INbRmoZL8l8qC2b4te7LXi16rLM0AdT0AFEfUDRXbeiWhaxv) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：minimize-added-capabilities
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checks for containers in Kubernetes Deployments with added capabilities beyond the default set, increasing security risks.

## PoC

```yaml
id: minimize-added-capabilities

info:
  name: Minimize container added capabilities
  author: princechaddha
  severity: high
  description: Checks for containers in Kubernetes Deployments with added capabilities beyond the default set, increasing security risks.
  impact: |
    Containers with additional capabilities are granted more privileges than necessary, potentially allowing them to bypass intended security restrictions. This increases the risk of exploitation and unauthorized access.
  remediation: |
    Ensure that no unnecessary capabilities are added to containers within Kubernetes Deployments. Use security contexts to define the minimum necessary privileges.
  reference:
    - https://kubernetes.io/docs/tasks/configure-pod-container/security-context/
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
        for (const container of deployment.spec.template.spec.containers) {
          if (container.securityContext && container.securityContext.capabilities && container.securityContext.capabilities.add && container.securityContext.capabilities.add.length > 0) {
            let addedCaps = container.securityContext.capabilities.add.join(', ');
            let result = (`Deployment '${deployment.metadata.name}' in namespace '${deployment.metadata.namespace}' has added capabilities: ${addedCaps}.`);
            Export(result);
          }
        }

    extractors:
      - type: dsl
        dsl:
          - response
# digest: 4a0a004730450220124114af021a11a80719774956bdf248b9fe97cbdd61e61433f28a48ee96a92f022100a5e1f40ae680a3d7ea7f2933bbb23962fbc28fe442ddcae9688f6c6137e31dc8:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_minimize-added-capabilities-minimize-container-added-capabilities.yaml`](../../pocs/2025/2025_minimize-added-capabilities-minimize-container-added-capabilities.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/kubernetes/deployments/k8s-minimize-added-capabilities.yaml
- https://hub.armosec.io/docs/c-0200
- https://www.tenable.com/audits/items/CIS_RedHat_OpenShift_Container_Platform_4_v1.3.0_L1.audit:a6461164711511708966362cd0802295
- https://www.redhat.com/en/blog/container-tidbits-adding-capabilities-container
- https://oneuptime.com/blog/post/2026-02-09-linux-capabilities-minimal-privileges/view
- https://www.cybereason.com/blog/container-escape-all-you-need-is-cap-capabilities
- https://dev.to/hexshift/restricting-container-capabilities-reducing-the-kernel-attack-surface-in-docker-5952
- https://www.azadvertizer.net/azpolicyadvertizer/c26596ff-4d70-4e6a-9a30-c2506bd2f80c.html
- https://securitylabs.datadoghq.com/articles/container-security-fundamentals-part-3/
- https://github.com/equinor/radix-platform/issues/992
