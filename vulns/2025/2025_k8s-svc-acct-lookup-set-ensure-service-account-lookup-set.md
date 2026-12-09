---
title: 'k8s-svc-acct-lookup-set: Ensure service-account-lookup set'
cve: ''
severity: 中危
type: ''
vendor: ''
product: k8s svc acct lookup set
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/kubernetes/security-compliance/k8s-svc-acct-lookup-set.yaml
biupoc_url: https://poc.biu.life/ti/ToI4OTAQWP97F0riSz5BZsh9xZTRFApGEB7nyFn41bN7kW1nbnYYmzHiUCUumegzXwqX0LECBhEygYflSTGJbLvzB-RGyE8n
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.9.0
- https://www.tenable.com/audits/items/CIS_Kubernetes_v1.24_v1.0.0_Level_1_Master.audit:bdc5fb298f5b94b6779d3481d59adb6a
- https://github.com/kubernetes/kubernetes/issues/24167
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/kubernetes-policies/kubernetes-policy-index/ensure-that-the-service-account-lookup-argument-is-set-to-true
- https://support.icompaas.com/support/solutions/articles/62000234670-ensure-that-the-service-account-lookup-argument-is-set-to-true
- https://kubernetes.io/docs/concepts/security/service-accounts/
- https://kubernetes.io/docs/tasks/configure-pod-container/configure-service-account/
---

# k8s-svc-acct-lookup-set: Ensure service-account-lookup set

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ToI4OTAQWP97F0riSz5BZsh9xZTRFApGEB7nyFn41bN7kW1nbnYYmzHiUCUumegzXwqX0LECBhEygYflSTGJbLvzB-RGyE8n) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：k8s svc acct lookup set
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checks if the service-account-lookup argument is set to true in the API server configuration, which is essential for verifying service accounts against the stored secrets.

## PoC

```yaml
id: k8s-svc-acct-lookup-set

info:
  name: Ensure service-account-lookup set
  author: princechaddha
  severity: medium
  description: Checks if the service-account-lookup argument is set to true in the API server configuration, which is essential for verifying service accounts against the stored secrets.
  impact: |
    Without the service-account-lookup argument set to true, the API server may not verify service accounts against stored secrets, potentially allowing unauthorized access.
  remediation: |
    Set the service-account-lookup argument to true in the API server's startup arguments or configuration file to ensure proper verification of service accounts.
  reference:
    - https://kubernetes.io/docs/admin/kube-apiserver/
  tags: cloud,devops,kubernetes,security,devsecops,api-server,k8s,k8s-cluster-security

variables:
  argument: "service-account-lookup=true"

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
          - "service-account-lookup=true"
        negative: true

    extractors:
      - type: dsl
        dsl:
          - '"API server configuration is missing the \"" + argument + "\" argument."'
# digest: 4a0a00473045022100880d4b0ddc34b06c0b560b2e2d92022db55d209936cbe76a99bdc4ee3da823a90220288c9316fc2ee7ed8ca406b7f9946b39a9d533c2af4d78a763128fc581d16d2f:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_k8s-svc-acct-lookup-set-ensure-service-account-lookup-set.yaml`](../../pocs/2025/2025_k8s-svc-acct-lookup-set-ensure-service-account-lookup-set.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/kubernetes/security-compliance/k8s-svc-acct-lookup-set.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.9.0
- https://www.tenable.com/audits/items/CIS_Kubernetes_v1.24_v1.0.0_Level_1_Master.audit:bdc5fb298f5b94b6779d3481d59adb6a
- https://github.com/kubernetes/kubernetes/issues/24167
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/kubernetes-policies/kubernetes-policy-index/ensure-that-the-service-account-lookup-argument-is-set-to-true
- https://support.icompaas.com/support/solutions/articles/62000234670-ensure-that-the-service-account-lookup-argument-is-set-to-true
- https://kubernetes.io/docs/concepts/security/service-accounts/
- https://kubernetes.io/docs/tasks/configure-pod-container/configure-service-account/
