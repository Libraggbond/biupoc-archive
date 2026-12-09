---
title: 'kubernetes-enterprise-manager: Kubernetes Enterprise Manager Detect'
cve: ''
severity: 低危
type: ''
vendor: ''
product: Kubernetes Enterprise Manager
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/kubernetes-enterprise-manager.yaml
biupoc_url: https://poc.biu.life/ti/VIxWhUjew74rI7PKXih9jzDTf-Bdab3K1W_mHqJTPs4yYf649v8HqAJyvUeNbU7w_jRsl7ztOMQ-TR4RvKK3jwg2XoWFB_s
references:
- https://enterprise-k8s.arcgis.com/en/11.5/administer/monitor-and-manage-your-organization.htm
- https://blogs.oracle.com/observability/monitor-weblogic-on-kubernetes-using-oracle-enterprise-manager
- https://www.fairwinds.com/blog/enterprise-kubernetes-management
- https://www.spectrocloud.com/blog/what-is-an-enterprise-kubernetes-management-platform
- https://www.redhat.com/en/topics/containers/what-is-enterprise-kubernetes
- https://www.manageengine.com/products/applications_manager/kubernetes-monitoring.html
- https://www.eginnovations.com/documentation/Kubernetes/How-to-Monitor-the-Kubernetes-Cluster-Using-eG-Enterprise.htm
- https://kubernetes.io/docs/reference/command-line-tools-reference/kube-controller-manager/
- https://www.portainer.io/blog/enterprise-kubernetes-management-platform
- https://www.dynatrace.com/technologies/kubernetes-monitoring/
---

# kubernetes-enterprise-manager: Kubernetes Enterprise Manager Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/VIxWhUjew74rI7PKXih9jzDTf-Bdab3K1W_mHqJTPs4yYf649v8HqAJyvUeNbU7w_jRsl7ztOMQ-TR4RvKK3jwg2XoWFB_s) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Kubernetes Enterprise Manager
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

fofa: app="Kubernetes-Enterprise-Manager"

## PoC

```yaml
id: kubernetes-enterprise-manager

info:
  name: Kubernetes Enterprise Manager Detect
  author: pussycat0x
  severity: info
  verified: false
  description: |-
    fofa: app="Kubernetes-Enterprise-Manager"
  tags: kubernetes,enterprise,manager,detect
  created: 2024/01/05

rules:
  r0:
    request:
      method: GET
      path: /metrics
    expression: response.status == 200 && response.body.bcontains(b"Kubernetes Enterprise Manager")
expression: r0()
```

独立文件：[`pocs/2025/2025_kubernetes-enterprise-manager-kubernetes-enterprise-manager-detect.yaml`](../../pocs/2025/2025_kubernetes-enterprise-manager-kubernetes-enterprise-manager-detect.yaml)


## 参考链接

- 来源：https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/kubernetes-enterprise-manager.yaml
- https://enterprise-k8s.arcgis.com/en/11.5/administer/monitor-and-manage-your-organization.htm
- https://blogs.oracle.com/observability/monitor-weblogic-on-kubernetes-using-oracle-enterprise-manager
- https://www.fairwinds.com/blog/enterprise-kubernetes-management
- https://www.spectrocloud.com/blog/what-is-an-enterprise-kubernetes-management-platform
- https://www.redhat.com/en/topics/containers/what-is-enterprise-kubernetes
- https://www.manageengine.com/products/applications_manager/kubernetes-monitoring.html
- https://www.eginnovations.com/documentation/Kubernetes/How-to-Monitor-the-Kubernetes-Cluster-Using-eG-Enterprise.htm
- https://kubernetes.io/docs/reference/command-line-tools-reference/kube-controller-manager/
- https://www.portainer.io/blog/enterprise-kubernetes-management-platform
- https://www.dynatrace.com/technologies/kubernetes-monitoring/
