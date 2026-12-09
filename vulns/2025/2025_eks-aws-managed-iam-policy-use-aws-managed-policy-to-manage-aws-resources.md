---
title: 'eks-aws-managed-iam-policy: Use AWS-managed policy to manage AWS resources'
cve: ''
severity: 高危
type: ''
vendor: ''
product: eks
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/eks/eks-aws-managed-iam-policy.yaml
biupoc_url: https://poc.biu.life/ti/vTwpPfVPmvrI9zUP23AA2QnTLY19HTnzoj9nJ6Jc_lwk16a4v2LflHwFfjUn3GVNSig0KtAR2dNPSxCoOyH4qKDIOK3N7Krh1j3aCllo5b_B
references:
- https://docs.aws.amazon.com/eks/latest/userguide/security-iam-awsmanpol.html
- https://www.binadox.com/blog/binadox-article-eks-aws-managed-iam-policy/
- https://docs.aws.amazon.com/aws-managed-policy/latest/reference/AmazonEKSServicePolicy.html
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/eks/eks-iam-managed-policy-networking.yaml
- https://docs.aws.amazon.com/eks/latest/userguide/security-iam-service-with-iam.html
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.1
- https://stackoverflow.com/questions/58328607/which-aws-managed-policy-includes-permission-to-create-eks-clusters
- https://aws.amazon.com/about-aws/whats-new/2023/10/amazon-eks-customer-managed-iam-policies/
---

# eks-aws-managed-iam-policy: Use AWS-managed policy to manage AWS resources

> 数据来源：[BiuPoC](https://poc.biu.life/ti/vTwpPfVPmvrI9zUP23AA2QnTLY19HTnzoj9nJ6Jc_lwk16a4v2LflHwFfjUn3GVNSig0KtAR2dNPSxCoOyH4qKDIOK3N7Krh1j3aCllo5b_B) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：eks
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that all Amazon EKS clusters use the "AmazonEKSClusterPolicy" managed policy to efficiently manage the resources that you use with the EKS service. This policy grants Kubernetes the necessary permissions to handle resources on your behalf.

## PoC

```yaml
id: eks-aws-managed-iam-policy

info:
  name: Use AWS-managed policy to manage AWS resources
  author: princechaddha
  severity: high
  description: |
    Ensure that all Amazon EKS clusters use the "AmazonEKSClusterPolicy" managed policy to efficiently manage the resources that you use with the EKS service. This policy grants Kubernetes the necessary permissions to handle resources on your behalf.
  impact: |
    Without the AmazonEKSClusterPolicy, Kubernetes may not have the required permissions to perform essential operations like EC2:CreateTags, which are needed for proper resource management and identification.
  remediation: |
    Attach the AmazonEKSClusterPolicy to the IAM role associated with your EKS cluster using either the AWS Console or AWS CLI.
  reference:
    - https://www.trendmicro.com/cloudoneconformity/knowledge-base/aws/EKS/eks-aws-managed-iam-policy.html
    - https://docs.aws.amazon.com/eks/latest/userguide/service_IAM_role.html
  tags: cloud,devops,aws,amazon,eks,aws-cloud-config

variables:
  region: "us-east-1"

flow: |
  code(1)
  for(let cluster of iterate(template.clusters)){
    set("cluster", cluster)
    code(2)
    code(3)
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
      aws eks describe-cluster --region $region --name $cluster --query 'cluster.roleArn' --output json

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
          - "arn:aws:iam::aws:policy/AmazonEKSClusterPolicy"
        negative: true

      - type: word
        words:
          - "["

    extractors:
      - type: dsl
        dsl:
          - '"EKS cluster " + cluster + " does not have AmazonEKSClusterPolicy attached to its IAM role"'
# digest: 4b0a00483046022100cb188ea7a1c621443962e0752bbd3c2ed69bff4d32f2235fdc081775da96d4e1022100b1f30b371acb9baa1fa798187a7a003c496d9b10b73f163722b365498bdd289e:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_eks-aws-managed-iam-policy-use-aws-managed-policy-to-manage-aws-resources.yaml`](../../pocs/2025/2025_eks-aws-managed-iam-policy-use-aws-managed-policy-to-manage-aws-resources.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/eks/eks-aws-managed-iam-policy.yaml
- https://docs.aws.amazon.com/eks/latest/userguide/security-iam-awsmanpol.html
- https://www.binadox.com/blog/binadox-article-eks-aws-managed-iam-policy/
- https://docs.aws.amazon.com/aws-managed-policy/latest/reference/AmazonEKSServicePolicy.html
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/eks/eks-iam-managed-policy-networking.yaml
- https://docs.aws.amazon.com/eks/latest/userguide/security-iam-service-with-iam.html
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.2.1
- https://stackoverflow.com/questions/58328607/which-aws-managed-policy-includes-permission-to-create-eks-clusters
- https://aws.amazon.com/about-aws/whats-new/2023/10/amazon-eks-customer-managed-iam-policies/
