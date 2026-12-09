---
title: 'eks-managed-policy-ecr-access: Use AWS-managed policy to access Amazon ECR Repositories'
cve: ''
severity: 高危
type: ''
vendor: ''
product: eks managed policy ecr access
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/eks/eks-managed-policy-ecr-access.yaml
biupoc_url: https://poc.biu.life/ti/1PHiw18TUyee2zsXniABVNfWyQxXPo_j7MeFaU744wSnxZhQCUGVOzQsq61XxeiOR2GF7RYpmxASRlLJtm3IGIPbcG0knq1KeY2GdItduvMaj1HN50ZiC1jx-hIYpkaQdQ
references:
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/EKS/managed-policy-ecr-access.html
- https://docs.aws.amazon.com/AmazonECR/latest/userguide/security-iam-awsmanpol.html
- https://docs.aws.amazon.com/AmazonECR/latest/userguide/ECR_on_EKS.html
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.1
- https://docs.aws.amazon.com/eks/latest/userguide/security-iam-awsmanpol.html
- https://docs.aws.amazon.com/aws-managed-policy/latest/reference/AmazonEC2ContainerRegistryReadOnly.html
---

# eks-managed-policy-ecr-access: Use AWS-managed policy to access Amazon ECR Repositories

> 数据来源：[BiuPoC](https://poc.biu.life/ti/1PHiw18TUyee2zsXniABVNfWyQxXPo_j7MeFaU744wSnxZhQCUGVOzQsq61XxeiOR2GF7RYpmxASRlLJtm3IGIPbcG0knq1KeY2GdItduvMaj1HN50ZiC1jx-hIYpkaQdQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：eks managed policy ecr access
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that all EKS cluster node groups use the "AmazonEC2ContainerRegistryReadOnly" managed policy to access Amazon ECR repositories. This policy provides read-only access to Amazon EC2 Container Registry (ECR) repositories.

## PoC

```yaml
id: eks-managed-policy-ecr-access

info:
  name: Use AWS-managed policy to access Amazon ECR Repositories
  author: princechaddha
  severity: high
  description: |
    Ensure that all EKS cluster node groups use the "AmazonEC2ContainerRegistryReadOnly" managed policy to access Amazon ECR repositories. This policy provides read-only access to Amazon EC2 Container Registry (ECR) repositories.
  impact: |
    Without the AmazonEC2ContainerRegistryReadOnly policy, EKS node groups cannot pull container images from ECR repositories, which will prevent pods from starting and running properly.
  remediation: |
    Attach the AmazonEC2ContainerRegistryReadOnly policy to the IAM role associated with your EKS node groups using either the AWS Console or AWS CLI.
  reference:
    - https://www.trendmicro.com/cloudoneconformity/knowledge-base/aws/EKS/managed-policy-ecr-access.html
    - https://docs.aws.amazon.com/AmazonECR/latest/userguide/ecr_managed_policies.html
  tags: cloud,devops,aws,amazon,eks,aws-cloud-config

variables:
  region: "us-east-1"

flow: |
  code(1)
  for(let cluster of iterate(template.clusters)){
    set("cluster", cluster)
    code(2)
    for(let nodegroup of iterate(template.nodegroups)){
      set("nodegroup", nodegroup)
      code(3)
      code(4)
    }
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
      aws eks list-nodegroups --region $region --cluster-name $cluster --query 'nodegroups' --output json

    extractors:
      - type: json
        name: nodegroups
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
      aws eks describe-nodegroup --region $region --cluster-name $cluster --nodegroup-name $nodegroup --query 'nodegroup.nodeRole' --output json

    extractors:
      - type: json
        name: rolearn
        internal: true
        json:
          - '.'

  - engine:
      - sh
      - bash
    source: |
      aws iam list-attached-role-policies --role-name $(echo $rolearn | cut -d'/' -f2) --query 'AttachedPolicies[*].PolicyArn' --output json

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "arn:aws:iam::aws:policy/AmazonEC2ContainerRegistryReadOnly"
        negative: true

      - type: word
        words:
          - "["

    extractors:
      - type: dsl
        dsl:
          - '"EKS node group " + nodegroup + " in cluster " + cluster + " does not have AmazonEC2ContainerRegistryReadOnly policy attached to its IAM role"'
# digest: 4b0a00483046022100dfff86549934385d864486861683a6edb57b79f605a4d9fe4ec39ae73e89441a022100b9baaea0b29a98600ba9ac840f7ff8b99be1fd58679e781a011a6fe2bc8c0bfd:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_eks-managed-policy-ecr-access-use-aws-managed-policy-to-access-amazon-ecr-repositories.yaml`](../../pocs/2025/2025_eks-managed-policy-ecr-access-use-aws-managed-policy-to-access-amazon-ecr-repositories.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/eks/eks-managed-policy-ecr-access.yaml
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/EKS/managed-policy-ecr-access.html
- https://docs.aws.amazon.com/AmazonECR/latest/userguide/security-iam-awsmanpol.html
- https://docs.aws.amazon.com/AmazonECR/latest/userguide/ECR_on_EKS.html
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.1
- https://docs.aws.amazon.com/eks/latest/userguide/security-iam-awsmanpol.html
- https://docs.aws.amazon.com/aws-managed-policy/latest/reference/AmazonEC2ContainerRegistryReadOnly.html
