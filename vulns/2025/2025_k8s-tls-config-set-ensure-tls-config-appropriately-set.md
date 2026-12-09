---
title: 'k8s-tls-config-set: Ensure TLS config appropriately set'
cve: ''
severity: 中危
type: ''
vendor: ''
product: k8s
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/kubernetes/security-compliance/k8s-tls-config-set.yaml
biupoc_url: https://poc.biu.life/ti/t7ad5eAEQ9Bbqver0ZUYNqldIaUBgLi_NoeQi2eMkcyBiUSHsx0EOIqjwJ2kqwXo8ZkIL3F7nEqD1_axNG7rJwuh3uhoExNfuzw
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.9.0
- https://github.com/projectdiscovery/nuclei-templates
- https://kubernetes.io/docs/tasks/tls/managing-tls-in-a-cluster/
- https://gateway-api.sigs.k8s.io/guides/tls/
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/kubernetes-policies/kubernetes-policy-index/ensure-that-the-tls-cert-file-and-tls-private-key-file-arguments-are-set-as-appropriate
- https://www.tenable.com/audits/items/CIS_Kubernetes_v1.24_v1.0.0_Level_1_Master.audit:aaedbcc106016c41b47c3de3aaf173d2
- https://support.icompaas.com/support/solutions/articles/62000234666-ensure-that-the-tls-cert-file-and-tls-private-key-file-arguments-are-set-as-appropriate
- https://semaphore.io/blog/kubernetes-ssl-tls
- https://devopscube.com/configure-ingress-tls-kubernetes/
- https://snyk.io/blog/setting-up-ssl-tls-for-kubernetes-ingress/
---

# k8s-tls-config-set: Ensure TLS config appropriately set

> 数据来源：[BiuPoC](https://poc.biu.life/ti/t7ad5eAEQ9Bbqver0ZUYNqldIaUBgLi_NoeQi2eMkcyBiUSHsx0EOIqjwJ2kqwXo8ZkIL3F7nEqD1_axNG7rJwuh3uhoExNfuzw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：k8s
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checks if the tls-cert-file and tls-private-key-file arguments are properly set in the API server configuration, which is essential for secure communication.

## PoC

```yaml
id: k8s-tls-config-set

info:
  name: Ensure TLS config appropriately set
  author: princechaddha
  severity: medium
  description: Checks if the tls-cert-file and tls-private-key-file arguments are properly set in the API server configuration, which is essential for secure communication.
  impact: |
    The absence of tls-cert-file and tls-private-key-file arguments means that the API server may not use TLS for secure communications, leading to potential security risks.
  remediation: |
    Configure the API server to use tls-cert-file and tls-private-key-file that point to a valid certificate and key file respectively. This setting should be part of the API server startup arguments or in its configuration file.
  reference:
    - https://kubernetes.io/docs/admin/kube-apiserver/
  tags: cloud,devops,kubernetes,security,devsecops,api-server,k8s,k8s-cluster-security

variables:
  argument: "tls-cert-file or tls-private-key-file"

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: |
      kubectl get pods -n kube-system -l component=kube-apiserver -o jsonpath="{.items[*].spec.containers[*].command}"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - 'kube-apiserver'

      - type: word
        words:
          - "tls-cert-file"
          - "tls-private-key-file"
        negative: true

    extractors:
      - type: dsl
        dsl:
          - '"API server configuration is missing the " + argument + " argument."'
# digest: 4b0a00483046022100eeadc58483658f17e52458fd0c95b7e098f822f5cc807b3a05d93f52ba386d0a022100dc8ad28fad0b70db919a9c2eb3aed0f52797399558aecc52fc4ee26c50ee1476:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_k8s-tls-config-set-ensure-tls-config-appropriately-set.yaml`](../../pocs/2025/2025_k8s-tls-config-set-ensure-tls-config-appropriately-set.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/kubernetes/security-compliance/k8s-tls-config-set.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.9.0
- https://github.com/projectdiscovery/nuclei-templates
- https://kubernetes.io/docs/tasks/tls/managing-tls-in-a-cluster/
- https://gateway-api.sigs.k8s.io/guides/tls/
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/kubernetes-policies/kubernetes-policy-index/ensure-that-the-tls-cert-file-and-tls-private-key-file-arguments-are-set-as-appropriate
- https://www.tenable.com/audits/items/CIS_Kubernetes_v1.24_v1.0.0_Level_1_Master.audit:aaedbcc106016c41b47c3de3aaf173d2
- https://support.icompaas.com/support/solutions/articles/62000234666-ensure-that-the-tls-cert-file-and-tls-private-key-file-arguments-are-set-as-appropriate
- https://semaphore.io/blog/kubernetes-ssl-tls
- https://devopscube.com/configure-ingress-tls-kubernetes/
- https://snyk.io/blog/setting-up-ssl-tls-for-kubernetes-ingress/
