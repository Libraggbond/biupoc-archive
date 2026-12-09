---
title: 'k8s-svc-acct-key: Ensure service-account-key-file set'
cve: ''
severity: 中危
type: ''
vendor: ''
product: k8s svc acct key
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/kubernetes/security-compliance/k8s-svc-acct-key.yaml
biupoc_url: https://poc.biu.life/ti/b9urp3svypVI8qSU79Z3qzQMOkg5t0fhM5jmO58rd25SJmKePZW6bYTHsmZuNstHPgCBItU9D1vEtAeLnzl3RsZgFjjF
references:
- https://github.com/projectdiscovery/nuclei-templates/releases/tag/v9.9.0
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.9.0
- https://projectdiscovery.io/blog/kubernetes
- https://github.com/projectdiscovery/nuclei-templates
- https://kubernetes.io/docs/reference/access-authn-authz/service-accounts-admin/
- https://kubernetes.io/docs/tasks/configure-pod-container/configure-service-account/
- https://github.com/k3s-io/k3s/discussions/4173
---

# k8s-svc-acct-key: Ensure service-account-key-file set

> 数据来源：[BiuPoC](https://poc.biu.life/ti/b9urp3svypVI8qSU79Z3qzQMOkg5t0fhM5jmO58rd25SJmKePZW6bYTHsmZuNstHPgCBItU9D1vEtAeLnzl3RsZgFjjF) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：k8s svc acct key
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checks if the service-account-key-file argument is properly set in the API server configuration, which is critical for validating service account tokens.

## PoC

```yaml
id: k8s-svc-acct-key

info:
  name: Ensure service-account-key-file set
  author: princechaddha
  severity: medium
  description: Checks if the service-account-key-file argument is properly set in the API server configuration, which is critical for validating service account tokens.
  impact: |
    The absence of the service-account-key-file argument means that the API server might not perform robust authentication checks for service accounts, potentially allowing unauthorized access.
  remediation: |
    Configure the API server to use a service-account-key-file that points to a valid private key used to sign service account tokens. This setting should be part of the API server startup arguments or in its configuration file.
  reference:
    - https://kubernetes.io/docs/admin/kube-apiserver/
  tags: cloud,devops,kubernetes,security,devsecops,api-server,k8s,k8s-cluster-security

variables:
  argument: "service-account-key-file"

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
          - "service-account-key-file"
        negative: true

    extractors:
      - type: dsl
        dsl:
          - '"API server configuration is missing the " + argument + " argument."'
# digest: 490a0046304402205ad5cf2ea51311668b71b3ba9acff690115a3f9b15e997406d41351a3244d7fe022019182b0be129f25cea061265dfca2908064de2c5b0c7bcb7dae19411250573c7:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_k8s-svc-acct-key-ensure-service-account-key-file-set.yaml`](../../pocs/2025/2025_k8s-svc-acct-key-ensure-service-account-key-file-set.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/kubernetes/security-compliance/k8s-svc-acct-key.yaml
- https://github.com/projectdiscovery/nuclei-templates/releases/tag/v9.9.0
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.9.0
- https://projectdiscovery.io/blog/kubernetes
- https://github.com/projectdiscovery/nuclei-templates
- https://kubernetes.io/docs/reference/access-authn-authz/service-accounts-admin/
- https://kubernetes.io/docs/tasks/configure-pod-container/configure-service-account/
- https://github.com/k3s-io/k3s/discussions/4173
