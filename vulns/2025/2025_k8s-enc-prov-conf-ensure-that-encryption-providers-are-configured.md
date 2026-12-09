---
title: 'k8s-enc-prov-conf: Ensure that encryption providers are configured'
cve: ''
severity: 中危
type: ''
vendor: ''
product: k8s-enc-prov-conf
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/kubernetes/security-compliance/k8s-enc-prov-conf.yaml
biupoc_url: https://poc.biu.life/ti/KXoPUMwQwgkNBHtdb9qDMxzVgxXBmDdkYIY2SXPd8ZPtEb6-6-gzTByVplo6mzTwnWqS4a_kYNGEdJSCS-4Km6S4Ky3oLxbrkSgXykM6P-VIaA
references:
- https://kubernetes.io/docs/tasks/administer-cluster/encrypt-data/
- https://www.tenable.com/audits/items/CIS_Kubernetes_v1.8.0_Level_1_Master.audit:99984ef41683cd50bc12d2fd3b0ec2bf
- https://oneuptime.com/blog/post/2026-02-09-encrypt-kubernetes-secrets-rest-encryption-config/view
- https://www.plural.sh/blog/a-practical-guide-to-kubernetes-encryption-at-rest/
- https://medium.com/@GiteshWadhwa/encrypting-kubernetes-secrets-at-rest-using-kubernetes-encryption-providers-769ec18eed25
- https://support.icompaas.com/support/solutions/articles/62000234658-ensure-that-encryption-providers-are-appropriately-configured
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.9.0
- https://github.com/kubernetes-sigs/aws-encryption-provider
---

# k8s-enc-prov-conf: Ensure that encryption providers are configured

> 数据来源：[BiuPoC](https://poc.biu.life/ti/KXoPUMwQwgkNBHtdb9qDMxzVgxXBmDdkYIY2SXPd8ZPtEb6-6-gzTByVplo6mzTwnWqS4a_kYNGEdJSCS-4Km6S4Ky3oLxbrkSgXykM6P-VIaA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：k8s-enc-prov-conf
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checks if encryption providers are appropriately configured in Kubernetes, ensuring that data at rest is secured.

## PoC

```yaml
id: k8s-enc-prov-conf

info:
  name: Ensure that encryption providers are configured
  author: princechaddha
  severity: medium
  description: Checks if encryption providers are appropriately configured in Kubernetes, ensuring that data at rest is secured.
  impact: |
    Misconfigured encryption providers can lead to unsecured data at rest, potentially exposing sensitive information to unauthorized access.
  remediation: |
    Ensure that the encryption provider configuration file is set up correctly and referenced properly in the API server configuration. Encryption should be enabled and configured according to the security best practices.
  reference:
    - https://kubernetes.io/docs/tasks/administer-cluster/encrypt-data/
  tags: cloud,devops,kubernetes,devsecops,encryption,k8s,k8s-cluster-security

variables:
  argument: "encryption-provider-config"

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
          - "encryption-provider-config"
        negative: true

    extractors:
      - type: dsl
        dsl:
          - '"API server configuration is missing the " + argument + " argument"'
# digest: 4a0a0047304502205ab93eb0e4f6e7d6b0405d50ba19f684eb6fbbeb812f0c0961c325a1aecc4606022100b81ba15df48e22dbd390af168cfdfb1c075831c841a09a01098dd0043f5f12bb:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_k8s-enc-prov-conf-ensure-that-encryption-providers-are-configured.yaml`](../../pocs/2025/2025_k8s-enc-prov-conf-ensure-that-encryption-providers-are-configured.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/kubernetes/security-compliance/k8s-enc-prov-conf.yaml
- https://kubernetes.io/docs/tasks/administer-cluster/encrypt-data/
- https://www.tenable.com/audits/items/CIS_Kubernetes_v1.8.0_Level_1_Master.audit:99984ef41683cd50bc12d2fd3b0ec2bf
- https://oneuptime.com/blog/post/2026-02-09-encrypt-kubernetes-secrets-rest-encryption-config/view
- https://www.plural.sh/blog/a-practical-guide-to-kubernetes-encryption-at-rest/
- https://medium.com/@GiteshWadhwa/encrypting-kubernetes-secrets-at-rest-using-kubernetes-encryption-providers-769ec18eed25
- https://support.icompaas.com/support/solutions/articles/62000234658-ensure-that-encryption-providers-are-appropriately-configured
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.9.0
- https://github.com/kubernetes-sigs/aws-encryption-provider
