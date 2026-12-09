---
title: 'k8s-svc-acct-issuer-set: Checks if service-account-issuer is correctly configured'
cve: ''
severity: 中危
type: ''
vendor: ''
product: k8s svc acct issuer set
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/kubernetes/security-compliance/k8s-svc-acct-issuer-set.yaml
biupoc_url: https://poc.biu.life/ti/ffUn_8HYu_IRwe-pzfC4rBEpC6xLetEa3XwdyPzVhXBtGiLoGAVaSWJzde9ThpBDgeMVt5P7SAe1MgI6Z1uLtgHDgA8iNMlCjb46Cza1oqoXyFDcrHvsg0SC-qb7
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.9.0
- https://kubernetes.io/docs/tasks/configure-pod-container/configure-service-account/
- https://kubernetes.io/docs/reference/access-authn-authz/service-accounts-admin/
- https://kubernetes.io/docs/reference/command-line-tools-reference/kube-apiserver/
- https://developer.hashicorp.com/vault/docs/auth/kubernetes
- https://github.com/kubernetes/kubernetes/issues/99470
- https://github.com/projectdiscovery/nuclei-templates
---

# k8s-svc-acct-issuer-set: Checks if service-account-issuer is correctly configured

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ffUn_8HYu_IRwe-pzfC4rBEpC6xLetEa3XwdyPzVhXBtGiLoGAVaSWJzde9ThpBDgeMVt5P7SAe1MgI6Z1uLtgHDgA8iNMlCjb46Cza1oqoXyFDcrHvsg0SC-qb7) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：k8s svc acct issuer set
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checks if the service-account-issuer argument is correctly configured in the API server, critical for issuing valid service tokens.

## PoC

```yaml
id: k8s-svc-acct-issuer-set

info:
  name: Checks if service-account-issuer is correctly configured
  author: princechaddha
  severity: medium
  description: Checks if the service-account-issuer argument is correctly configured in the API server, critical for issuing valid service tokens.
  impact: |
    If the service-account-issuer argument is not set, the API server may issue tokens that are not accepted by other services, leading to authentication failures.
  remediation: |
    Set the service-account-issuer argument to a valid issuer URL in the API server's startup arguments or configuration file. This ensures the tokens issued are trusted across services.
  reference:
    - https://kubernetes.io/docs/tasks/configure-pod-container/configure-service-account/
  tags: cloud,devops,kubernetes,devsecops,api-server,k8s,k8s-cluster-security

variables:
  argument: "service-account-issuer"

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
          - "service-account-issuer"
        negative: true

    extractors:
      - type: dsl
        dsl:
          - '"API server configuration lacks the " + argument + " argument."'
# digest: 4a0a00473045022100979349abc90ce4e32c16343c9f0da1aa01ff42bf6fb49a77b1dd3865b2e79e6702206b28a3cef6bdd843bc3de19c8e958ab5bfa61a589846317d5a7b94d939f03369:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_k8s-svc-acct-issuer-set-checks-if-service-account-issuer-is-correctly-configured.yaml`](../../pocs/2025/2025_k8s-svc-acct-issuer-set-checks-if-service-account-issuer-is-correctly-configured.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/kubernetes/security-compliance/k8s-svc-acct-issuer-set.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.9.0
- https://kubernetes.io/docs/tasks/configure-pod-container/configure-service-account/
- https://kubernetes.io/docs/reference/access-authn-authz/service-accounts-admin/
- https://kubernetes.io/docs/reference/command-line-tools-reference/kube-apiserver/
- https://developer.hashicorp.com/vault/docs/auth/kubernetes
- https://github.com/kubernetes/kubernetes/issues/99470
- https://github.com/projectdiscovery/nuclei-templates
