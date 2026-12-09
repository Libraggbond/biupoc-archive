---
title: 'k8s-image-pull-policy-always: Image Pull Policy set to Always'
cve: ''
severity: 低危
type: ''
vendor: ''
product: k8s-image-pull-policy-always
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/kubernetes/deployments/k8s-image-pull-policy-always.yaml
biupoc_url: https://poc.biu.life/ti/m2s-9YzkRZ2iolOUNl68b23dQ80-t08E2K48jT-bLTqISI6iqaBG83HeSfha7ThYdvmMvuNPlYDpjReRx7pgRtpZDDZSTcKuFlBH
references:
- https://kubernetes.io/docs/concepts/containers/images/
- https://refine.dev/blog/kubernetes-image-pull-policy/
- https://kubernetes.io/blog/2025/05/12/kubernetes-v1-33-ensure-secret-pulled-images-alpha/
- https://www.groundcover.com/learn/kubernetes/imagepullpolicy
- https://oneuptime.com/blog/post/2026-02-09-image-pull-policy-always-ifnotpresent-never/view
- https://www.fairwinds.com/blog/kubernetes-devops-tip-5-why-setting-imagepullpolicy-to-always-is-more-necessary-than-you-think
- https://www.reddit.com/r/kubernetes/comments/126i7xd/i_dontt_understand_imagepullpolicy_always/
- https://stackoverflow.com/questions/71769218/kubernetes-imagepullpolicyalways-behavior-change
- https://github.com/kubernetes/kubernetes/issues/15609
---

# k8s-image-pull-policy-always: Image Pull Policy set to Always

> 数据来源：[BiuPoC](https://poc.biu.life/ti/m2s-9YzkRZ2iolOUNl68b23dQ80-t08E2K48jT-bLTqISI6iqaBG83HeSfha7ThYdvmMvuNPlYDpjReRx7pgRtpZDDZSTcKuFlBH) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：k8s-image-pull-policy-always
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensures that Kubernetes deployments have the image pull policy set to 'Always', which guarantees the most up-to-date version of the image is used.

## PoC

```yaml
id: k8s-image-pull-policy-always

info:
  name: Image Pull Policy set to Always
  author: princechaddha
  severity: low
  description: Ensures that Kubernetes deployments have the image pull policy set to 'Always', which guarantees the most up-to-date version of the image is used.
  impact: |
    Not setting the image pull policy to 'Always' may cause pods to use outdated versions of images, which can lead to security vulnerabilities if the images contain fixes or updates.
  remediation: Update the image pull policy in Kubernetes Deployments to 'Always' to ensure that the latest container images are always used.
  reference:
    - https://kubernetes.io/docs/concepts/containers/images/#updating-images
  tags: cloud,devops,kubernetes,k8s,devsecops,deployments,images,docker,k8s-cluster-security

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
        if (!deployment.spec.template.spec.containers.every(container => container.imagePullPolicy === 'Always')) {
          let result = (`Deployment '${deployment.metadata.name}' in namespace '${deployment.metadata.namespace}' does not have image pull policy set to Always.`);
          Export(result);
        }

    extractors:
      - type: dsl
        dsl:
          - response
# digest: 490a0046304402206b99c38b3c7a728baebe728ad16916a649d1322ef1140913ac8a43488309469302202a8458215efee01be4f2529788717cc7d34fd874acf2b990e5fc46bf99cf79d4:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_k8s-image-pull-policy-always-image-pull-policy-set-to-always.yaml`](../../pocs/2025/2025_k8s-image-pull-policy-always-image-pull-policy-set-to-always.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/kubernetes/deployments/k8s-image-pull-policy-always.yaml
- https://kubernetes.io/docs/concepts/containers/images/
- https://refine.dev/blog/kubernetes-image-pull-policy/
- https://kubernetes.io/blog/2025/05/12/kubernetes-v1-33-ensure-secret-pulled-images-alpha/
- https://www.groundcover.com/learn/kubernetes/imagepullpolicy
- https://oneuptime.com/blog/post/2026-02-09-image-pull-policy-always-ifnotpresent-never/view
- https://www.fairwinds.com/blog/kubernetes-devops-tip-5-why-setting-imagepullpolicy-to-always-is-more-necessary-than-you-think
- https://www.reddit.com/r/kubernetes/comments/126i7xd/i_dontt_understand_imagepullpolicy_always/
- https://stackoverflow.com/questions/71769218/kubernetes-imagepullpolicyalways-behavior-change
- https://github.com/kubernetes/kubernetes/issues/15609
