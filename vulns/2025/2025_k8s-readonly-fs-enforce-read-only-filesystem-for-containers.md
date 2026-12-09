---
title: 'k8s-readonly-fs: Enforce Read-Only Filesystem for Containers'
cve: ''
severity: 高危
type: ''
vendor: ''
product: k8s readonly fs
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/kubernetes/pods/k8s-readonly-fs.yaml
biupoc_url: https://poc.biu.life/ti/WHgX46dkdy5GkkgaBTXtI3R0OycDSJd8Hka9hsA7RTpvD8SXNe1C3LfvDZbMC86ca11nGLz-3WM8QQpeGW420Qa_ENNYxwbrfu1fmlXcysk
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.9.0
- https://nuclei-templates.com/vulnerability/dast/
- https://github.com/projectdiscovery/nuclei-templates
- https://open-policy-agent.github.io/gatekeeper-library/website/validation/read-only-root-filesystem/
- https://thorsten-hans.com/read-only-filesystems-in-docker-and-kubernetes/
- https://oneuptime.com/blog/post/2026-02-09-readonly-root-filesystem-immutable-containers/view
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/kubernetes-policies/kubernetes-policy-index/bc-k8s-21
- https://hub.datree.io/built-in-rules/ensure-read-only-filesystem
- https://www.azadvertizer.net/azpolicyadvertizer/df49d893-a74c-421d-bc95-c663042e5b80.html
- https://artifacthub.io/packages/gatekeeper/gatekeeper-policies/k8spspreadonlyrootfilesystem
---

# k8s-readonly-fs: Enforce Read-Only Filesystem for Containers

> 数据来源：[BiuPoC](https://poc.biu.life/ti/WHgX46dkdy5GkkgaBTXtI3R0OycDSJd8Hka9hsA7RTpvD8SXNe1C3LfvDZbMC86ca11nGLz-3WM8QQpeGW420Qa_ENNYxwbrfu1fmlXcysk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：k8s readonly fs
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checks for containers that do not use a read-only filesystem, which can prevent malicious write operations at runtime

## PoC

```yaml
id: k8s-readonly-fs

info:
  name: Enforce Read-Only Filesystem for Containers
  author: princechaddha
  severity: critical
  description: Checks for containers that do not use a read-only filesystem, which can prevent malicious write operations at runtime
  impact: |
    Not using a read-only filesystem can expose containers to risks of malicious modifications at runtime, compromising the container's integrity and security.
  remediation: Configure containers to use read-only filesystems where possible to enhance security and minimize risk of unauthorized data modification
  reference:
    - https://kubernetes.io/docs/concepts/storage/volumes/#mount-propagation
  tags: cloud,devops,kubernetes,k8s,devsecops,pods,k8s-cluster-security

flow: |
  code(1);
  for (let container of template.items) {
    set("container", container)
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
          - '.items[].spec.containers[]'

javascript:
  - code: |
        container = JSON.parse(template.container);
        if (!container.securityContext || container.securityContext.readOnlyRootFilesystem !== true) {
          let result = (`Container '${container.name}' in pod '${container.metadata.name}' in namespace '${container.metadata.namespace}' does not use a read-only filesystem.`);
          Export(result);
        }

    extractors:
      - type: dsl
        dsl:
          - response
# digest: 4b0a00483046022100e3596893317c8a414533a2b8fb4ca04a05ea66062f6894c524d8a174ca4a74c9022100bee07744b2e1a3408a7edf68cc978da235bc8e54f0b5eac7e65d61186a809070:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_k8s-readonly-fs-enforce-read-only-filesystem-for-containers.yaml`](../../pocs/2025/2025_k8s-readonly-fs-enforce-read-only-filesystem-for-containers.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/kubernetes/pods/k8s-readonly-fs.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.9.0
- https://nuclei-templates.com/vulnerability/dast/
- https://github.com/projectdiscovery/nuclei-templates
- https://open-policy-agent.github.io/gatekeeper-library/website/validation/read-only-root-filesystem/
- https://thorsten-hans.com/read-only-filesystems-in-docker-and-kubernetes/
- https://oneuptime.com/blog/post/2026-02-09-readonly-root-filesystem-immutable-containers/view
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/kubernetes-policies/kubernetes-policy-index/bc-k8s-21
- https://hub.datree.io/built-in-rules/ensure-read-only-filesystem
- https://www.azadvertizer.net/azpolicyadvertizer/df49d893-a74c-421d-bc95-c663042e5b80.html
- https://artifacthub.io/packages/gatekeeper/gatekeeper-policies/k8spspreadonlyrootfilesystem
