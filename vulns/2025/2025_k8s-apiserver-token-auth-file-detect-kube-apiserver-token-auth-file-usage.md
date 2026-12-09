---
title: 'k8s-apiserver-token-auth-file: Detect kube-apiserver --token-auth-file usage'
cve: ''
severity: 高危
type: ''
vendor: ''
product: k8s kube-apiserver
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/kubernetes/security-compliance/k8s-apiserver-token-auth-file.yaml
biupoc_url: https://poc.biu.life/ti/bFUuVB-JLcAfu3PQQLh09zlipDkbOcxk0MFIBudFsJePVgv7D41H9baAly33SdXmmsa31FnRsBGVQJDSio_eaeBbe_aV_HO5FkTm9Sx9
references:
- https://kubernetes.io/docs/reference/command-line-tools-reference/kube-apiserver/
- https://kubernetes.io/docs/reference/access-authn-authz/authentication/
- https://hub.armosec.io/docs/c-0114
- https://arthurchiao.art/blog/cracking-k8s-authn/
- https://github.com/kubernetes/minikube/issues/8762
- https://kubescape.io/docs/controls/c-0114/
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/kubernetes-policies/kubernetes-policy-index/ensure-that-the-token-auth-file-parameter-is-not-set
- https://stackoverflow.com/questions/43072514/kubernetes-how-to-enable-api-server-bearer-token-auth
- https://goteleport.com/blog/kubernetes-api-access-security/
- https://www.cncf.io/blog/2020/07/31/kubernetes-rbac-101-authentication/
---

# k8s-apiserver-token-auth-file: Detect kube-apiserver --token-auth-file usage

> 数据来源：[BiuPoC](https://poc.biu.life/ti/bFUuVB-JLcAfu3PQQLh09zlipDkbOcxk0MFIBudFsJePVgv7D41H9baAly33SdXmmsa31FnRsBGVQJDSio_eaeBbe_aV_HO5FkTm9Sx9) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：k8s kube-apiserver
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Detects whether kube-apiserver includes the --token-auth-file startup argument.

## PoC

```yaml
id: k8s-apiserver-token-auth-file

info:
  name: Detect kube-apiserver --token-auth-file usage
  author: songyaeji
  severity: high
  description: Detects whether kube-apiserver includes the --token-auth-file startup argument.
  impact: |
    If the API server is started with --token-auth-file, static token file authentication may be allowed, which can enable long-lived or poorly managed tokens and weaken cluster authentication posture.
  remediation: |
    Remove the --token-auth-file argument from the kube-apiserver startup flags (e.g., edit
    /etc/kubernetes/manifests/kube-apiserver.yaml) or ensure any tokens in that file are rotated
    and managed securely. Prefer dynamic, short-lived service account tokens and RBAC.
  reference:
    - https://kubernetes.io/docs/reference/command-line-tools-reference/kube-apiserver/
  tags: cloud,devops,kubernetes,security,devsecops,api-server,k8s,k8s-cluster-security

variables:
  argument: "--token-auth-file"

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
          - "{{argument}}"

    extractors:
      - type: dsl
        dsl:
          - '"kube-apiserver is configured with " + argument + ". Review and remove if unnecessary."'
# digest: 490a004630440220406c76857bf007a985f74be4f4f7f85f7f8da773fb9d363ae9deb4995c4155b10220309ba2bba33bee584dc505e418d7ed08ab3aef4beac30fe1888fa3bccba92797:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_k8s-apiserver-token-auth-file-detect-kube-apiserver-token-auth-file-usage.yaml`](../../pocs/2025/2025_k8s-apiserver-token-auth-file-detect-kube-apiserver-token-auth-file-usage.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/kubernetes/security-compliance/k8s-apiserver-token-auth-file.yaml
- https://kubernetes.io/docs/reference/command-line-tools-reference/kube-apiserver/
- https://kubernetes.io/docs/reference/access-authn-authz/authentication/
- https://hub.armosec.io/docs/c-0114
- https://arthurchiao.art/blog/cracking-k8s-authn/
- https://github.com/kubernetes/minikube/issues/8762
- https://kubescape.io/docs/controls/c-0114/
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/kubernetes-policies/kubernetes-policy-index/ensure-that-the-token-auth-file-parameter-is-not-set
- https://stackoverflow.com/questions/43072514/kubernetes-how-to-enable-api-server-bearer-token-auth
- https://goteleport.com/blog/kubernetes-api-access-security/
- https://www.cncf.io/blog/2020/07/31/kubernetes-rbac-101-authentication/
