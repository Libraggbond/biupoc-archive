---
title: 'k8s-readonly-rootfs: Pods with read-only root filesystem'
cve: ''
severity: 中危
type: ''
vendor: ''
product: k8s readonly rootfs
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/kubernetes/pods/k8s-readonly-rootfs.yaml
biupoc_url: https://poc.biu.life/ti/T49seYR8M6J_Q689w9R7G5EcvbGpdCv9E3WHqJtEncKYMWj8eZs9vF7LabV2NLRP_BH3CtOTLsxOOALIK2KAzhbB91Zoqw8Gww
references:
- https://kubernetes.io/docs/tasks/configure-pod-container/security-context/
- https://open-policy-agent.github.io/gatekeeper-library/website/validation/read-only-root-filesystem/
- https://medium.com/datamindedbe/improve-the-security-of-pods-on-kubernetes-3e4a81534674
- https://thorsten-hans.com/read-only-filesystems-in-docker-and-kubernetes/
- https://hub.datree.io/built-in-rules/ensure-read-only-filesystem
- https://www.azadvertizer.net/azpolicyadvertizer/df49d893-a74c-421d-bc95-c663042e5b80.html
- https://kyverno.io/policies/best-practices/require-ro-rootfs/require-ro-rootfs/
- https://stackoverflow.com/questions/75225581/readonlyrootfilesystem-prevents-my-code-from-writing-logs
- https://developer.pingidentity.com/devops/reference/readOnlyFilesystem.html
- https://docs.nginx.com/waf/configure/kubernetes-read-only/
---

# k8s-readonly-rootfs: Pods with read-only root filesystem

> 数据来源：[BiuPoC](https://poc.biu.life/ti/T49seYR8M6J_Q689w9R7G5EcvbGpdCv9E3WHqJtEncKYMWj8eZs9vF7LabV2NLRP_BH3CtOTLsxOOALIK2KAzhbB91Zoqw8Gww) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：k8s readonly rootfs
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checks for pods and containers running with a read-only root filesystem to prevent modifications to the filesystem, enhancing security.

## PoC

```yaml
id: k8s-readonly-rootfs

info:
  name: Pods with read-only root filesystem
  author: princechaddha
  severity: medium
  description: Checks for pods and containers running with a read-only root filesystem to prevent modifications to the filesystem, enhancing security.
  impact: |
    Running containers with a read-only root filesystem ensures that applications are not able to write to the filesystem or modify existing content. This is a common security practice to prevent malicious changes.
  remediation: |
    Configure all pods and containers to have their root filesystem set to read-only mode. This can be achieved by setting the securityContext.readOnlyRootFilesystem parameter to true in the pod or container configuration.
  reference:
    - https://kubernetes.io/docs/concepts/policy/pod-security-policy/#volumes-and-file-systems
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
          if (container.securityContext && container.securityContext.readOnlyRootFilesystem !== true) {
            let result = (`Container '${container.name}' in pod '${podData.pod}' is not running with a read-only root filesystem.`);
            Export(result);
          }
        });

    extractors:
      - type: dsl
        dsl:
          - response
# digest: 4a0a00473045022100a7b48676a224172a58389ab7a0e3bfab88d82412b94a449b2f4568848ef7d6f20220660e303dd733119023821c2a1059a03fc9fb6e01220f066d8217a868e5cf9c64:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_k8s-readonly-rootfs-pods-with-read-only-root-filesystem.yaml`](../../pocs/2025/2025_k8s-readonly-rootfs-pods-with-read-only-root-filesystem.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/kubernetes/pods/k8s-readonly-rootfs.yaml
- https://kubernetes.io/docs/tasks/configure-pod-container/security-context/
- https://open-policy-agent.github.io/gatekeeper-library/website/validation/read-only-root-filesystem/
- https://medium.com/datamindedbe/improve-the-security-of-pods-on-kubernetes-3e4a81534674
- https://thorsten-hans.com/read-only-filesystems-in-docker-and-kubernetes/
- https://hub.datree.io/built-in-rules/ensure-read-only-filesystem
- https://www.azadvertizer.net/azpolicyadvertizer/df49d893-a74c-421d-bc95-c663042e5b80.html
- https://kyverno.io/policies/best-practices/require-ro-rootfs/require-ro-rootfs/
- https://stackoverflow.com/questions/75225581/readonlyrootfilesystem-prevents-my-code-from-writing-logs
- https://developer.pingidentity.com/devops/reference/readOnlyFilesystem.html
- https://docs.nginx.com/waf/configure/kubernetes-read-only/
