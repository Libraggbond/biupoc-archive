---
title: 'k8s-apiserver-anonymous-access: Ensure kube-apiserver --anonymous-auth is explicitly disabled'
cve: ''
severity: 高危
type: ''
vendor: ''
product: k8s apiserver
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/kubernetes/security-compliance/k8s-apiserver-anonymous-access.yaml
biupoc_url: https://poc.biu.life/ti/sOReShGmV_ikQbSX9n6dYKRPxZCYJzXh8eyBzC3wiz3eG-4bWY6_B3l4OrFb2OZRvsq_iwGD5kFcaSVy0y521A1i8EA__pAGlKNM768U5oMAvmhXpVv0R6guZaEAEZ0
references:
- https://kubeops.net/kubernetes-security-library/measures/32-best-practices-for-disabling-anonymous-requests-to-the-kubernetes-api-server
- https://github.com/kubernetes/enhancements/blob/master/keps/sig-auth/4633-anonymous-auth-configurable-endpoints/README.md
- https://dev.to/azalio/securing-kubernetes-api-server-health-checks-without-anonymous-access-31f9
- https://support.icompaas.com/support/solutions/articles/62000234741-ensure-that-the-anonymous-auth-argument-is-set-to-false
- https://raesene.github.io/blog/2023/03/18/lets-talk-about-anonymous-access-to-Kubernetes/
- https://hub.armosec.io/docs/c-0113
- https://docs.kics.io/latest/queries/kubernetes-queries/1de5cc51-f376-4638-a940-20f2e85ae238/
- https://www.tenable.com/audits/items/CIS_Kubernetes_v1.8.0_Level_1_Master.audit:d7c0c468c30e7c412883d0ccaed0a1ad
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/kubernetes-policies/kubernetes-policy-index/ensure-that-the-anonymous-auth-argument-is-set-to-false-1
- https://cloudsecdocs.com/containers/theory/secure_components/api_server/
---

# k8s-apiserver-anonymous-access: Ensure kube-apiserver --anonymous-auth is explicitly disabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/sOReShGmV_ikQbSX9n6dYKRPxZCYJzXh8eyBzC3wiz3eG-4bWY6_B3l4OrFb2OZRvsq_iwGD5kFcaSVy0y521A1i8EA__pAGlKNM768U5oMAvmhXpVv0R6guZaEAEZ0) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：k8s apiserver
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checks whether kube-apiserver explicitly sets --anonymous-auth=false in its startup arguments.

## PoC

```yaml
id: k8s-apiserver-anonymous-access

info:
  name: Ensure kube-apiserver --anonymous-auth is explicitly disabled
  author: songyaeji
  severity: high
  description: Checks whether kube-apiserver explicitly sets --anonymous-auth=false in its startup arguments.
  impact: |
    If --anonymous-auth is not explicitly disabled, anonymous unauthenticated requests might be allowed,
    enabling unauthenticated access to cluster resources.
  remediation: |
    Edit the kube-apiserver manifest (e.g., /etc/kubernetes/manifests/kube-apiserver.yaml) or startup flags
    and ensure "--anonymous-auth=false" is present in the apiserver arguments.
  reference:
    - https://kubernetes.io/docs/reference/command-line-tools-reference/kube-apiserver/
  tags: cloud,devops,kubernetes,security,devsecops,api-server,k8s,k8s-cluster-security

variables:
  argument: "--anonymous-auth=false"

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: |
      kubectl get pods -n kube-system -l component=kube-apiserver -o jsonpath="{.items[*].spec.containers[*].command}" 2>/dev/null || \
      kubectl get pods -n kube-system -l k8s-app=kube-apiserver -o jsonpath="{.items[*].spec.containers[*].command}" 2>/dev/null || \
      kubectl get pods -n kube-system -o jsonpath="{.items[?(@.metadata.name.indexOf('kube-apiserver')>=0)].spec.containers[*].command}" 2>/dev/null || \
      echo ""
    matchers-condition: and
    matchers:
      - type: word
        words:
          - 'kube-apiserver'
      - type: word
        words:
          - "{{argument}}"
        negative: true

    extractors:
      - type: dsl
        dsl:
          - '"kube-apiserver configuration does not explicitly set " + argument + ". This may allow anonymous access."'
# digest: 4a0a00473045022100d0c4bd2d21dce35e0c47b2d42500b6f9db81b0b3e5c5f7c27969c09297fa84110220190d2e14c1518c8cd02de2d1b1db103825aaf277c283bf400106ca9250da7f32:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_k8s-apiserver-anonymous-access-ensure-kube-apiserver-anonymous-auth-is-explicitly-disabled.yaml`](../../pocs/2025/2025_k8s-apiserver-anonymous-access-ensure-kube-apiserver-anonymous-auth-is-explicitly-disabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/kubernetes/security-compliance/k8s-apiserver-anonymous-access.yaml
- https://kubeops.net/kubernetes-security-library/measures/32-best-practices-for-disabling-anonymous-requests-to-the-kubernetes-api-server
- https://github.com/kubernetes/enhancements/blob/master/keps/sig-auth/4633-anonymous-auth-configurable-endpoints/README.md
- https://dev.to/azalio/securing-kubernetes-api-server-health-checks-without-anonymous-access-31f9
- https://support.icompaas.com/support/solutions/articles/62000234741-ensure-that-the-anonymous-auth-argument-is-set-to-false
- https://raesene.github.io/blog/2023/03/18/lets-talk-about-anonymous-access-to-Kubernetes/
- https://hub.armosec.io/docs/c-0113
- https://docs.kics.io/latest/queries/kubernetes-queries/1de5cc51-f376-4638-a940-20f2e85ae238/
- https://www.tenable.com/audits/items/CIS_Kubernetes_v1.8.0_Level_1_Master.audit:d7c0c468c30e7c412883d0ccaed0a1ad
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/kubernetes-policies/kubernetes-policy-index/ensure-that-the-anonymous-auth-argument-is-set-to-false-1
- https://cloudsecdocs.com/containers/theory/secure_components/api_server/
