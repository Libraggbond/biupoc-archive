---
title: 'eks-iam-managed-policy-networking: Use AWS-managed policy to Manage Networking Resources'
cve: ''
severity: 高危
type: ''
vendor: ''
product: eks-iam-managed-policy-networking
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/eks/eks-iam-managed-policy-networking.yaml
biupoc_url: https://poc.biu.life/ti/P2g9Bi2L24QbxG5lTi3pSxlt10PdVZ1eE2HWXqB7claabU2G3S2hxonE2f9qGvTCwgbHkurVOxY8rkrpSWJ3adW42CLWyb4SpT4a4M9KVMZlAVWCmMSQ0YLf5i4
references:
- https://docs.aws.amazon.com/eks/latest/userguide/security-iam-awsmanpol.html
- https://docs.aws.amazon.com/aws-managed-policy/latest/reference/AmazonEKSNetworkingPolicy.html
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/eks/eks-iam-managed-policy-networking.yaml
- https://www.binadox.com/blog/binadox-article-eks-iam-managed-policy-networking/
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/EKS/eks-iam-managed-policy-networking.html
- https://docs.aws.amazon.com/aws-managed-policy/latest/reference/AmazonEKSClusterPolicy.html
- https://iamtrail.com/policies/AmazonEKSNetworkingPolicy/
- https://docs.aws.amazon.com/eks/latest/userguide/cni-iam-role.html
---

# eks-iam-managed-policy-networking: Use AWS-managed policy to Manage Networking Resources

> 数据来源：[BiuPoC](https://poc.biu.life/ti/P2g9Bi2L24QbxG5lTi3pSxlt10PdVZ1eE2HWXqB7claabU2G3S2hxonE2f9qGvTCwgbHkurVOxY8rkrpSWJ3adW42CLWyb4SpT4a4M9KVMZlAVWCmMSQ0YLf5i4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：eks-iam-managed-policy-networking
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that all Amazon EKS cluster node groups use the "AmazonEKS_CNI_Policy" managed policy to manage cloud networking resources effectively. This policy provides the necessary permissions to the Amazon VPC CNI Plugin for managing network interfaces.

## PoC

```yaml
id: eks-iam-managed-policy-networking

info:
  name: Use AWS-managed policy to Manage Networking Resources
  author: princechaddha
  severity: high
  description: |
    Ensure that all Amazon EKS cluster node groups use the "AmazonEKS_CNI_Policy" managed policy to manage cloud networking resources effectively. This policy provides the necessary permissions to the Amazon VPC CNI Plugin for managing network interfaces.
  impact: |
    Without the AmazonEKS_CNI_Policy, the VPC CNI plugin cannot properly manage network interfaces, which will affect pod networking and communication within the EKS cluster.
  remediation: |
    Attach the AmazonEKS_CNI_Policy to the IAM role associated with your EKS node groups using either the AWS Console or AWS CLI.
  reference:
    - https://www.trendmicro.com/cloudoneconformity/knowledge-base/aws/EKS/eks-iam-managed-policy-networking.html
    - https://docs.aws.amazon.com/eks/latest/userguide/cni-iam-role.html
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
          - "arn:aws:iam::aws:policy/AmazonEKS_CNI_Policy"
        negative: true

      - type: word
        words:
          - "["

    extractors:
      - type: dsl
        dsl:
          - '"EKS node group " + nodegroup + " in cluster " + cluster + " does not have AmazonEKS_CNI_Policy attached to its IAM role"'
# digest: 4a0a00473045022023f8808874109fe7ecbba46a483828ba13f43be27154f5616fe50dc71b12cc43022100af8c38a314e3e68589d0d8fc67814595d173bc29827cdee00c0fcf3189049701:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_eks-iam-managed-policy-networking-use-aws-managed-policy-to-manage-networking-resources.yaml`](../../pocs/2025/2025_eks-iam-managed-policy-networking-use-aws-managed-policy-to-manage-networking-resources.yaml)


## 参考链接

- https://docs.aws.amazon.com/eks/latest/userguide/security-iam-awsmanpol.html
- https://docs.aws.amazon.com/aws-managed-policy/latest/reference/AmazonEKSNetworkingPolicy.html
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/eks/eks-iam-managed-policy-networking.yaml
- https://www.binadox.com/blog/binadox-article-eks-iam-managed-policy-networking/
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/EKS/eks-iam-managed-policy-networking.html
- https://docs.aws.amazon.com/aws-managed-policy/latest/reference/AmazonEKSClusterPolicy.html
- https://iamtrail.com/policies/AmazonEKSNetworkingPolicy/
- https://docs.aws.amazon.com/eks/latest/userguide/cni-iam-role.html
