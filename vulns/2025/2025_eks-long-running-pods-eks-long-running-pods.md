---
title: 'eks-long-running-pods: EKS Long Running Pods'
cve: ''
severity: 中危
type: ''
vendor: ''
product: eks-long-running-pods
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/eks/eks-long-running-pods.yaml
biupoc_url: https://poc.biu.life/ti/g9cdqKO2dcfzPUdENPwikw6axPs78iGcgjiXxgcx6jNmnwFhHtEzwr9cQv3CoFpYd9oWjCbpTSoU52Zt
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/aws/eks-long-running-pods.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.1
- https://github.com/princechaddha/nuclei-templates/blob/main/http/misconfiguration/aws/eks-long-running-pods.yaml
---

# eks-long-running-pods: EKS Long Running Pods

> 数据来源：[BiuPoC](https://poc.biu.life/ti/g9cdqKO2dcfzPUdENPwikw6axPs78iGcgjiXxgcx6jNmnwFhHtEzwr9cQv3CoFpYd9oWjCbpTSoU52Zt) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：eks-long-running-pods
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that Amazon Elastic Kubernetes Service (EKS) clusters do not have pods running for more than 30 days. Long-running pods may indicate stale deployments, potential security risks, or resource inefficiencies.

## PoC

```yaml
id: eks-long-running-pods

info:
  name: EKS Long Running Pods
  author: princechaddha
  severity: medium
  description: |
    Ensure that Amazon Elastic Kubernetes Service (EKS) clusters do not have pods running for more than 30 days. Long-running pods may indicate stale deployments, potential security risks, or resource inefficiencies.
  impact: |
    Long-running pods can lead to security vulnerabilities, outdated software versions, and inefficient resource utilization. They may also indicate a lack of proper deployment practices and maintenance.
  remediation: |
    Review and update long-running pods. Consider implementing proper deployment strategies, regular updates, and automated pod rotation policies.
  reference:
    - https://kubernetes.io/docs/concepts/workloads/pods/pod-lifecycle/
    - https://docs.aws.amazon.com/eks/latest/userguide/kubernetes-versions.html
  tags: cloud,devops,aws,amazon,eks,aws-cloud-config

variables:
  region: "us-east-1"
  days: "30"

flow: |
  code(1)
  for(let cluster of iterate(template.clusters)){
    set("cluster", cluster)
    code(2)
  }

self-contained: true

code:
  - engine:
      - sh
      - bash
    source: |
      aws eks list-clusters --region $region --query 'clusters' --output json

    extractors:
      - type: json
        name: clusters
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
      aws eks update-kubeconfig --name $cluster --region $region
      kubectl get pods --all-namespaces --field-selector=status.phase=Running --output=json | \
      jq -r --argjson days "$days" '.items[] |
      select((now - (.metadata.creationTimestamp | fromdate)) > ($days * 24 * 3600)) |
      .metadata.namespace + "/" + .metadata.name'

    matchers:
      - type: word
        words:
          - "/"

    extractors:
      - type: dsl
        dsl:
          - '"EKS cluster " + cluster + " has pods running for more than " + days + " days"'
# digest: 4a0a00473045022078e484dde6ab14a2c60f99ac9498ceac9733bddc7c21db406a696cf49974d53d022100b8fde680e4403da4247605f652a492812f19e6559cfd949652e11e22dadbf28e:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_eks-long-running-pods-eks-long-running-pods.yaml`](../../pocs/2025/2025_eks-long-running-pods-eks-long-running-pods.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/eks/eks-long-running-pods.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/aws/eks-long-running-pods.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.1
- https://github.com/princechaddha/nuclei-templates/blob/main/http/misconfiguration/aws/eks-long-running-pods.yaml
