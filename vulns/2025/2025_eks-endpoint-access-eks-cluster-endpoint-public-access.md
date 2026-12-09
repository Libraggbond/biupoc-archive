---
title: 'eks-endpoint-access: EKS Cluster Endpoint Public Access'
cve: ''
severity: 高危
type: ''
vendor: ''
product: eks endpoint access
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/eks/eks-endpoint-access.yaml
biupoc_url: https://poc.biu.life/ti/tqpYSgS5JIucagSWuVx2W4vrM_gxhbTb3IMFnCZsNjmKWSoWGbKLoHkj5xVnekmceYOuqHxUxPu-b7LI0cvs9NNUxRcx0Ig
references:
- https://docs.aws.amazon.com/eks/latest/userguide/cluster-endpoint.html
- https://docs.aws.amazon.com/eks/latest/userguide/config-cluster-endpoint.html
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/EKS/endpoint-access.html
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/eks/eks-endpoint-access.yaml
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/EKS/private-endpoint-public-access-disabled.html
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/aws-policies/aws-kubernetes-policies/bc-aws-kubernetes-2
- https://medium.com/@leocherian/amazon-eks-cluster-with-private-endpoint-e1c70ea1be5f
- https://repost.aws/questions/QUzt7rVMxKSZK8vhafgSHRUQ/updating-eks-server-endpoint-access-to-public-private-fails
- https://stackoverflow.com/questions/55283079/eks-cluster-api-endpoint-access-public-private
- https://www.convox.com/blog/improve-kubernetes-security-with-configurable-eks-endpoint-access-in-convox
---

# eks-endpoint-access: EKS Cluster Endpoint Public Access

> 数据来源：[BiuPoC](https://poc.biu.life/ti/tqpYSgS5JIucagSWuVx2W4vrM_gxhbTb3IMFnCZsNjmKWSoWGbKLoHkj5xVnekmceYOuqHxUxPu-b7LI0cvs9NNUxRcx0Ig) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：eks endpoint access
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that your Amazon EKS cluster's Kubernetes API server endpoint is not publicly accessible from the Internet in order to avoid exposing private data and minimizing security risks.

## PoC

```yaml
id: eks-endpoint-access

info:
  name: EKS Cluster Endpoint Public Access
  author: princechaddha
  severity: high
  description: |
    Ensure that your Amazon EKS cluster's Kubernetes API server endpoint is not publicly accessible from the Internet in order to avoid exposing private data and minimizing security risks.
  impact: |
    Publicly accessible EKS cluster endpoints expose your Kubernetes API server to potential unauthorized access and attacks, increasing the risk of data breaches and security compromises.
  remediation: |
    Configure the EKS cluster endpoint access to be private or restrict public access to specific IP addresses. Use VPC endpoints and security groups to control access to the Kubernetes API server.
  reference:
    - https://www.trendmicro.com/cloudoneconformity/knowledge-base/aws/EKS/endpoint-access.html
    - https://docs.aws.amazon.com/eks/latest/userguide/cluster-endpoint.html
  tags: cloud,devops,aws,amazon,eks,aws-cloud-config

variables:
  region: "us-east-1"

flow: |
  code(1)
  for(let clusterName of iterate(template.clusters)){
    set("cluster", clusterName)
    code(2)
  }

self-contained: true

code:
  - engine:
      - sh
      - bash
    source: |
      aws eks list-clusters --region $region --query 'clusters[]' --output json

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
      aws eks describe-cluster --name $cluster --region $region --query 'cluster.resourcesVpcConfig' --output json

    matchers-condition: and
    matchers:
      - type: word
        words:
          - '"endpointPublicAccess": true'

      - type: word
        words:
          - '"0.0.0.0/0"'

    extractors:
      - type: dsl
        dsl:
          - '"EKS cluster " + cluster + " has public endpoint access enabled with unrestricted CIDR (0.0.0.0/0)"'
# digest: 4a0a004730450220449d0874682b6d4ed40f71819e03f437222ad9b8f6b8cc21fc17bca8fda57714022100b3b986adfc06443888f8dc7148a6721b2dce6beabce549e0b74aebd6835d3f80:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_eks-endpoint-access-eks-cluster-endpoint-public-access.yaml`](../../pocs/2025/2025_eks-endpoint-access-eks-cluster-endpoint-public-access.yaml)


## 参考链接

- https://docs.aws.amazon.com/eks/latest/userguide/cluster-endpoint.html
- https://docs.aws.amazon.com/eks/latest/userguide/config-cluster-endpoint.html
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/EKS/endpoint-access.html
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/eks/eks-endpoint-access.yaml
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/EKS/private-endpoint-public-access-disabled.html
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/aws-policies/aws-kubernetes-policies/bc-aws-kubernetes-2
- https://medium.com/@leocherian/amazon-eks-cluster-with-private-endpoint-e1c70ea1be5f
- https://repost.aws/questions/QUzt7rVMxKSZK8vhafgSHRUQ/updating-eks-server-endpoint-access-to-public-private-fails
- https://stackoverflow.com/questions/55283079/eks-cluster-api-endpoint-access-public-private
- https://www.convox.com/blog/improve-kubernetes-security-with-configurable-eks-endpoint-access-in-convox
