---
title: 'eks-logging-kubes-api-calls: Enable CloudTrail Logging for Kubernetes API Calls'
cve: ''
severity: 高危
type: ''
vendor: ''
product: eks logging kubes api calls
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/eks/eks-logging-kubes-api-calls.yaml
biupoc_url: https://poc.biu.life/ti/g4shf9pTAOESSHhPbYkjL371LTh8OZJzz4xREhYHcBhHWK1JFMi5Qg2HxxR8MvdzaCRv4biw4WNe3niUGfru72b0n7RJwOzQI_2z6UqEFSBkJV2lp7YkQ4ZyqC1c9msS
references:
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/EKS/eks-logging-kubes-api-calls.html
- https://docs.aws.amazon.com/eks/latest/userguide/logging-using-cloudtrail.html
- https://www.binadox.com/blog/binadox-article-eks-logging-kubes-api-calls/
- https://docs.aws.amazon.com/eks/latest/best-practices/auditing-and-logging.html
- https://dev.to/aws-builders/amazon-eks-analyze-control-plane-and-cloudtrail-logs-for-better-detective-controls-3b3a
- https://seifrajhi.github.io/blog/eks-cloudtrail-audit-logs/
- https://kubex.ai/eks-best-practices/eks-logging/
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/EKS/eks-logging-kubes-api-calls.html
---

# eks-logging-kubes-api-calls: Enable CloudTrail Logging for Kubernetes API Calls

> 数据来源：[BiuPoC](https://poc.biu.life/ti/g4shf9pTAOESSHhPbYkjL371LTh8OZJzz4xREhYHcBhHWK1JFMi5Qg2HxxR8MvdzaCRv4biw4WNe3niUGfru72b0n7RJwOzQI_2z6UqEFSBkJV2lp7YkQ4ZyqC1c9msS) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：eks logging kubes api calls
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that CloudTrail logging is enabled for Amazon Elastic Kubernetes Service (EKS) clusters in order to record all Kubernetes API calls. Amazon CloudTrail records and documents all activities performed on EKS clusters.

## PoC

```yaml
id: eks-logging-kubes-api-calls

info:
  name: Enable CloudTrail Logging for Kubernetes API Calls
  author: princechaddha
  severity: high
  description: |
    Ensure that CloudTrail logging is enabled for Amazon Elastic Kubernetes Service (EKS) clusters in order to record all Kubernetes API calls. Amazon CloudTrail records and documents all activities performed on EKS clusters.
  impact: |
    Without CloudTrail logging enabled, there is no audit trail of API calls made to EKS clusters, making it difficult to track unauthorized access, investigate security incidents, and maintain compliance.
  remediation: |
    Enable CloudTrail logging for your EKS clusters by either starting logging on existing trails or creating a new multi-region trail if none exists.
  reference:
    - https://www.trendmicro.com/cloudoneconformity/knowledge-base/aws/EKS/eks-logging-kubes-api-calls.html
    - https://docs.aws.amazon.com/eks/latest/userguide/logging-using-cloudtrail.html
  tags: cloud,devops,aws,amazon,eks,aws-cloud-config

variables:
  region: "us-east-1"

flow: |
  code(1)
  for(let trailName of iterate(template.trails)){
    set("trail", trailName)
    code(2)
  }

self-contained: true

code:
  - engine:
      - sh
      - bash
    source: |
      aws cloudtrail list-trails --region $region --query 'Trails[*].Name' --output json

    extractors:
      - type: json
        name: trails
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
      aws cloudtrail get-trail-status --name $trail --region $region --query 'IsLogging' --output json

    matchers:
      - type: word
        words:
          - "false"

    extractors:
      - type: dsl
        dsl:
          - '"CloudTrail trail " + trail + " is not logging EKS API calls"'
# digest: 4a0a00473045022100f391ee451c3a69cb5835b4b0a2c35886c5905ac8d91adf05ea56546b3e4109ff02201fd66caa2a782620e962cecbdf4ff60f957dcecac3f8d53006d44b60d08d7672:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_eks-logging-kubes-api-calls-enable-cloudtrail-logging-for-kubernetes-api-calls.yaml`](../../pocs/2025/2025_eks-logging-kubes-api-calls-enable-cloudtrail-logging-for-kubernetes-api-calls.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/eks/eks-logging-kubes-api-calls.yaml
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/EKS/eks-logging-kubes-api-calls.html
- https://docs.aws.amazon.com/eks/latest/userguide/logging-using-cloudtrail.html
- https://www.binadox.com/blog/binadox-article-eks-logging-kubes-api-calls/
- https://docs.aws.amazon.com/eks/latest/best-practices/auditing-and-logging.html
- https://dev.to/aws-builders/amazon-eks-analyze-control-plane-and-cloudtrail-logs-for-better-detective-controls-3b3a
- https://seifrajhi.github.io/blog/eks-cloudtrail-audit-logs/
- https://kubex.ai/eks-best-practices/eks-logging/
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/EKS/eks-logging-kubes-api-calls.html
