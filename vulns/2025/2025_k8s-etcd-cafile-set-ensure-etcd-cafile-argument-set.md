---
title: 'k8s-etcd-cafile-set: Ensure etcd-cafile argument set'
cve: ''
severity: 中危
type: ''
vendor: ''
product: k8s etcd
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/kubernetes/security-compliance/k8s-etcd-cafile-set.yaml
biupoc_url: https://poc.biu.life/ti/U648V9x1XSX6AHoVXi_FEdpuDCN3hKQFvs1Mscy_AE2nMvhV2HzxPq19L5SrOVZEM95fi5vPSwhx3441HEogAx-P
references:
- https://www.tenable.com/audits/items/CIS_Kubernetes_v1.24_v1.0.0_Level_1_Master.audit:4d0abfb477002be93cbf980127a7cc41
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/kubernetes-policies/kubernetes-policy-index/ensure-that-the-etcd-cafile-argument-is-set-as-appropriate-1
- https://www.tenable.com/audits/items/CIS_Kubernetes_v1.1.0_Level_1.audit:c754d3236805ba1144e07873792775cd
- https://github.com/aquasecurity/kube-bench/blob/main/cfg/cis-1.10/etcd.yaml
- https://kubernetes.io/docs/tasks/administer-cluster/configure-upgrade-etcd/
- https://kubernetes.io/docs/reference/command-line-tools-reference/kube-apiserver/
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.9.0
- https://nuclei-templates.com/vulnerability/dast/
---

# k8s-etcd-cafile-set: Ensure etcd-cafile argument set

> 数据来源：[BiuPoC](https://poc.biu.life/ti/U648V9x1XSX6AHoVXi_FEdpuDCN3hKQFvs1Mscy_AE2nMvhV2HzxPq19L5SrOVZEM95fi5vPSwhx3441HEogAx-P) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：k8s etcd
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checks if the etcd-cafile argument is properly set in the etcd configuration, crucial for secure client connections to etcd.

## PoC

```yaml
id: k8s-etcd-cafile-set

info:
  name: Ensure etcd-cafile argument set
  author: princechaddha
  severity: medium
  description: Checks if the etcd-cafile argument is properly set in the etcd configuration, crucial for secure client connections to etcd.
  impact: |
    Without specifying the etcd-cafile argument, etcd might not establish secure and authenticated connections, leading to potential security breaches.
  remediation: |
    Configure etcd to use an etcd-cafile argument that points to a valid CA certificate bundle. This setting should be part of the etcd startup arguments or in its configuration file.
  reference:
    - https://etcd.io/docs/v3.5/op-guide/security/
  tags: cloud,devops,kubernetes,devsecops,etcd,k8s,k8s-cluster-security

variables:
  argument: "etcd-cafile"

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: |
      kubectl get pods -n kube-system -l component=etcd -o jsonpath="{.items[*].spec.containers[*].command}"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - 'etcd'

      - type: word
        words:
          - "etcd-cafile"
        negative: true

    extractors:
      - type: dsl
        dsl:
          - '"Etcd configuration is missing the " + argument + " argument"'
# digest: 4a0a00473045022100aa97336e7c860d64a098b48246981195a861cb3f16038a6a77881a0ce5af138602204efe8d546f3b736154378a7e2accc9dbbe807ecc77c3cefc8d8468be51ed96e6:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_k8s-etcd-cafile-set-ensure-etcd-cafile-argument-set.yaml`](../../pocs/2025/2025_k8s-etcd-cafile-set-ensure-etcd-cafile-argument-set.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/kubernetes/security-compliance/k8s-etcd-cafile-set.yaml
- https://www.tenable.com/audits/items/CIS_Kubernetes_v1.24_v1.0.0_Level_1_Master.audit:4d0abfb477002be93cbf980127a7cc41
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/kubernetes-policies/kubernetes-policy-index/ensure-that-the-etcd-cafile-argument-is-set-as-appropriate-1
- https://www.tenable.com/audits/items/CIS_Kubernetes_v1.1.0_Level_1.audit:c754d3236805ba1144e07873792775cd
- https://github.com/aquasecurity/kube-bench/blob/main/cfg/cis-1.10/etcd.yaml
- https://kubernetes.io/docs/tasks/administer-cluster/configure-upgrade-etcd/
- https://kubernetes.io/docs/reference/command-line-tools-reference/kube-apiserver/
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.9.0
- https://nuclei-templates.com/vulnerability/dast/
