---
title: 'k8s-image-tag-not-fixed: Image Tag should be fixed - not latest or blank'
cve: ''
severity: 低危
type: ''
vendor: ''
product: k8s-image-tag-not-fixed
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/kubernetes/deployments/k8s-image-tag-not-fixed.yaml
biupoc_url: https://poc.biu.life/ti/McOgmXEnsaWjsN-cGtZVwJWlay1SFi1nCUYvH1MATpj44sYgpKUnGxJNdTzPFR8cH9o_g7eC5Cc51gvMoM2xIRLnrzVZiHeSuQh48CKnKbcDk76SRkjhsQU
references:
- https://github.com/bridgecrewio/checkov/blob/main/checkov/kubernetes/checks/resource/k8s/ImageTagFixed.py
- https://sourcery.ai/vulnerabilities/ckv-k8s-14-latest-image-tag
- https://www.checkov.io/7.Scan%20Examples/Kubernetes.html
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.9.0
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/kubernetes-policies/kubernetes-policy-index/bc-k8s-13
- https://hub.datree.io/built-in-rules/ensure-image-pinned-version
- https://elastisys.io/welkin/user-guide/safeguards/enforce-no-latest-tag/
- https://kubeops.net/kubernetes-security-library/risks/38-using-the-latest-tag-in-container-image-versioning
---

# k8s-image-tag-not-fixed: Image Tag should be fixed - not latest or blank

> 数据来源：[BiuPoC](https://poc.biu.life/ti/McOgmXEnsaWjsN-cGtZVwJWlay1SFi1nCUYvH1MATpj44sYgpKUnGxJNdTzPFR8cH9o_g7eC5Cc51gvMoM2xIRLnrzVZiHeSuQh48CKnKbcDk76SRkjhsQU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：k8s-image-tag-not-fixed
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checks if Kubernetes Deployment container images are using tags other than 'latest' or blank, which can lead to unstable and unpredictable deployments.

## PoC

```yaml
id: k8s-image-tag-not-fixed

info:
  name: Image Tag should be fixed - not latest or blank
  author: princechaddha
  severity: low
  description: Checks if Kubernetes Deployment container images are using tags other than 'latest' or blank, which can lead to unstable and unpredictable deployments.
  impact: |
    Using 'latest' or blank image tags can result in deploying non-reproducible container images, potentially leading to unexpected application behavior and difficulties in troubleshooting.
  remediation: |
    Use specific image tags for all containers in Kubernetes Deployments to ensure reproducibility and stability of application deployments.
  reference:
    - https://kubernetes.io/docs/concepts/containers/images/
  tags: cloud,devops,kubernetes,k8s,devsecops,deployments,k8s-cluster-security

flow: |
  code(1);
  for (let deployment of template.items) {
    set("deployment",deployment)
    javascript(1);
  }

self-contained: true

code:
  - engine:
      - sh
      - bash
    source: kubectl get deployments --all-namespaces --output=json
    extractors:
      - type: json
        name: items
        internal: true
        json:
          - '.items[]'

javascript:
  - code: |
        deployment = JSON.parse(template.deployment);
        deployment.spec.template.spec.containers.forEach(container => {
          const tag = container.image.split(':').pop();
          if (tag === 'latest' || tag === '') {
            let result = (`Deployment '${deployment.metadata.name}' in namespace '${deployment.metadata.namespace}' uses 'latest' or blank image tag for container '${container.name}'.`);
            Export(result);
          }
        });

    extractors:
      - type: dsl
        dsl:
          - response
# digest: 490a0046304402205af00e8e402d32be2050dc9ea97a0fb6afc837008ecce4dbbab92fcab55ddab502206908326f89dd365d270fe3e5e41783ec68a6b1018c8eff18a2092b1ca020db72:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_k8s-image-tag-not-fixed-image-tag-should-be-fixed-not-latest-or-blank.yaml`](../../pocs/2025/2025_k8s-image-tag-not-fixed-image-tag-should-be-fixed-not-latest-or-blank.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/kubernetes/deployments/k8s-image-tag-not-fixed.yaml
- https://github.com/bridgecrewio/checkov/blob/main/checkov/kubernetes/checks/resource/k8s/ImageTagFixed.py
- https://sourcery.ai/vulnerabilities/ckv-k8s-14-latest-image-tag
- https://www.checkov.io/7.Scan%20Examples/Kubernetes.html
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.9.0
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/kubernetes-policies/kubernetes-policy-index/bc-k8s-13
- https://hub.datree.io/built-in-rules/ensure-image-pinned-version
- https://elastisys.io/welkin/user-guide/safeguards/enforce-no-latest-tag/
- https://kubeops.net/kubernetes-security-library/risks/38-using-the-latest-tag-in-container-image-versioning
