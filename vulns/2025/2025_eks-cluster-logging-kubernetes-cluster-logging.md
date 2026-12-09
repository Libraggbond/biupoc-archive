---
title: 'eks-cluster-logging: Kubernetes Cluster Logging'
cve: ''
severity: 低危
type: ''
vendor: ''
product: eks-cluster-logging
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/eks/eks-cluster-logging.yaml
biupoc_url: https://poc.biu.life/ti/ju5wLuoi1s9JVF6DALwAAt7npJXLsS42YzpxT3mFJ1n-Q0i3QSFhCZsPi-WNqlIgFJgbz-VMouvkDApJ7So
references:
- https://docs.aws.amazon.com/eks/latest/userguide/control-plane-logs.html
- https://docs.aws.amazon.com/prescriptive-guidance/latest/implementing-logging-monitoring-cloudwatch/kubernetes-eks-logging.html
- https://www.eksworkshop.com/docs/observability/logging/
- https://kubex.ai/eks-best-practices/eks-logging/
- https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-eks-cluster-logging.html
- https://oneuptime.com/blog/post/2026-02-12-configure-eks-cluster-logging/view
- https://aws-observability.github.io/observability-best-practices/guides/containers/aws-native/eks/log-aggregation/
- https://docs.aws.amazon.com/config/latest/developerguide/eks-cluster-logging-enabled.html
- https://github.com/aws-samples/amazon-eks-cluster-logging-remediation
- https://kubedemy.io/aws-eks-part-17-enable-cluster-logging-with-cloudwatch
---

# eks-cluster-logging: Kubernetes Cluster Logging

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ju5wLuoi1s9JVF6DALwAAt7npJXLsS42YzpxT3mFJ1n-Q0i3QSFhCZsPi-WNqlIgFJgbz-VMouvkDApJ7So) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：eks-cluster-logging
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that your Amazon Elastic Kubernetes Service (EKS) clusters have control plane logs enabled to publish API, audit, controller manager, scheduler and authenticator logs to AWS CloudWatch Logs.

## PoC

```yaml
id: eks-cluster-logging

info:
  name: Kubernetes Cluster Logging
  author: princechaddha
  severity: low
  description: |
    Ensure that your Amazon Elastic Kubernetes Service (EKS) clusters have control plane logs enabled to publish API, audit, controller manager, scheduler and authenticator logs to AWS CloudWatch Logs.
  impact: |
    Without control plane logging enabled, you lose visibility into API requests, authentication attempts, and cluster operations, making it difficult to monitor, troubleshoot, and audit cluster activities.
  remediation: |
    Enable control plane logging for your EKS cluster by configuring all log types (api, audit, authenticator, controllerManager, scheduler) in the cluster configuration.
  reference:
    - https://www.trendmicro.com/cloudoneconformity/knowledge-base/aws/EKS/cluster-logging.html
    - https://docs.aws.amazon.com/eks/latest/userguide/control-plane-logs.html
  tags: cloud,devops,aws,amazon,eks,aws-cloud-config

variables:
  region: "us-east-1"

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
      aws eks describe-cluster --region $region --name $cluster --query 'cluster.logging.clusterLogging[*].enabled' --output json

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "false"

      - type: word
        words:
          - "true"
        negative: true

    extractors:
      - type: dsl
        dsl:
          - '"EKS cluster " + cluster + " does not have control plane logging enabled"'
# digest: 4a0a0047304502207abbc7892b2cc08d5d295b171c31d5ae2ef322d6278e92f662aeb47c659f8885022100ba3672bb61d247c24db1fc1b6ef3cd256258f04a268d52faa5e8105261796fd7:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_eks-cluster-logging-kubernetes-cluster-logging.yaml`](../../pocs/2025/2025_eks-cluster-logging-kubernetes-cluster-logging.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/eks/eks-cluster-logging.yaml
- https://docs.aws.amazon.com/eks/latest/userguide/control-plane-logs.html
- https://docs.aws.amazon.com/prescriptive-guidance/latest/implementing-logging-monitoring-cloudwatch/kubernetes-eks-logging.html
- https://www.eksworkshop.com/docs/observability/logging/
- https://kubex.ai/eks-best-practices/eks-logging/
- https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-eks-cluster-logging.html
- https://oneuptime.com/blog/post/2026-02-12-configure-eks-cluster-logging/view
- https://aws-observability.github.io/observability-best-practices/guides/containers/aws-native/eks/log-aggregation/
- https://docs.aws.amazon.com/config/latest/developerguide/eks-cluster-logging-enabled.html
- https://github.com/aws-samples/amazon-eks-cluster-logging-remediation
- https://kubedemy.io/aws-eks-part-17-enable-cluster-logging-with-cloudwatch
