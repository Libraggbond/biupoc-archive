---
title: 'k8s-etcd-files-set: Ensure etcd cert and key set'
cve: ''
severity: 中危
type: ''
vendor: ''
product: k8s-etcd
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/kubernetes/security-compliance/k8s-etcd-files-set.yaml
biupoc_url: https://poc.biu.life/ti/7UBtYubHjmSY8H7lt_frdiFJv-E2ObrUCrar-jK2_Sd2nM7xAjAIMs7fT2S-5iafBngFMfNSkgV1BkkYIPbAky_ooW4
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.9.0
- https://www.tenable.com/audits/items/CIS_Kubernetes_v1.8.0_Level_1_Master.audit:b2ddf2769fd5af9ee3e2597e9cea8aef
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/kubernetes-policies/kubernetes-policy-index/ensure-that-the-etcd-certfile-and-etcd-keyfile-arguments-are-set-as-appropriate
- https://kubernetes.io/docs/tasks/administer-cluster/configure-upgrade-etcd/
- https://www.tenable.com/audits/items/CIS_Kubernetes_v1.1.0_Level_1.audit:5ab5e3affa61ec569e0171d1531dd87d
---

# k8s-etcd-files-set: Ensure etcd cert and key set

> 数据来源：[BiuPoC](https://poc.biu.life/ti/7UBtYubHjmSY8H7lt_frdiFJv-E2ObrUCrar-jK2_Sd2nM7xAjAIMs7fT2S-5iafBngFMfNSkgV1BkkYIPbAky_ooW4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：k8s-etcd
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checks if the etcd-certfile and etcd-keyfile arguments are properly set in the etcd server configuration, crucial for secure communication.

## PoC

```yaml
id: k8s-etcd-files-set

info:
  name: Ensure etcd cert and key set
  author: princechaddha
  severity: medium
  description: Checks if the etcd-certfile and etcd-keyfile arguments are properly set in the etcd server configuration, crucial for secure communication.
  impact: |
    If the etcd-certfile and etcd-keyfile arguments are not set, the etcd server might not encrypt its communications, potentially allowing unauthorized access to sensitive data.
  remediation: |
    Configure the etcd server to use etcd-certfile and etcd-keyfile arguments that point to valid certificate and key files respectively. This ensures that communications to and from the etcd server are properly encrypted.
  reference:
    - https://etcd.io/docs/v3.4.0/op-guide/security/
  tags: cloud,devops,kubernetes,devsecops,etcd,k8s,k8s-cluster-security

variables:
  argument: "etcd-certfile or etcd-keyfile"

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
          - "etcd-certfile"
          - "etcd-keyfile"
        negative: true

    extractors:
      - type: dsl
        dsl:
          - '"etcd server configuration is missing the " + argument + " arguments."'
# digest: 490a004630440220126894673e4731b91a0632913a7df5dbc3fd7db4beccdfa271ea70a8532046f0022078b3ed9498dd7c6cfe40608b955acdff647a7bd87e4e64177d065cf1e232c890:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_k8s-etcd-files-set-ensure-etcd-cert-and-key-set.yaml`](../../pocs/2025/2025_k8s-etcd-files-set-ensure-etcd-cert-and-key-set.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/kubernetes/security-compliance/k8s-etcd-files-set.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.9.0
- https://www.tenable.com/audits/items/CIS_Kubernetes_v1.8.0_Level_1_Master.audit:b2ddf2769fd5af9ee3e2597e9cea8aef
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/kubernetes-policies/kubernetes-policy-index/ensure-that-the-etcd-certfile-and-etcd-keyfile-arguments-are-set-as-appropriate
- https://kubernetes.io/docs/tasks/administer-cluster/configure-upgrade-etcd/
- https://www.tenable.com/audits/items/CIS_Kubernetes_v1.1.0_Level_1.audit:5ab5e3affa61ec569e0171d1531dd87d
