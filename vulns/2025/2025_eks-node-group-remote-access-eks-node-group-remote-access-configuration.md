---
title: 'eks-node-group-remote-access: EKS Node Group Remote Access Configuration'
cve: ''
severity: 高危
type: ''
vendor: ''
product: EKS Node Group Remote Access
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/eks/eks-node-group-remote-access.yaml
biupoc_url: https://poc.biu.life/ti/CIW3tGPZM_R5WWJJE7g9k8DFjG3I0dtnAnHGvn_QxPAdoCUgSC9ZUBK6CQFHNZi2GQIgdCk_BONDFCtXjrNYLFTirLrJQwwCkrIb0LowhtQEVt6SRmg
references:
- https://docs.aws.amazon.com/eks/latest/APIReference/API_RemoteAccessConfig.html
- https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-eks-nodegroup-remoteaccess.html
- https://docs.datadoghq.com/security/code_security/iac_security/iac_rules/cloudformation/aws/eks_node_group_remote_access/
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/EKS/eks-node-group-remote-access.html
- https://www.binadox.com/blog/binadox-article-eks-node-group-remote-access/
- https://registry.terraform.io/providers/hashicorp/aws/latest/docs/resources/eks_node_group
- https://discuss.hashicorp.com/t/remote-access-not-working-for-eks-node-groups/53194
---

# eks-node-group-remote-access: EKS Node Group Remote Access Configuration

> 数据来源：[BiuPoC](https://poc.biu.life/ti/CIW3tGPZM_R5WWJJE7g9k8DFjG3I0dtnAnHGvn_QxPAdoCUgSC9ZUBK6CQFHNZi2GQIgdCk_BONDFCtXjrNYLFTirLrJQwwCkrIb0LowhtQEVt6SRmg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：EKS Node Group Remote Access
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that Amazon EKS node groups are configured with appropriate remote access settings to maintain security and enable necessary administrative access.

## PoC

```yaml
id: eks-node-group-remote-access

info:
  name: EKS Node Group Remote Access Configuration
  author: princechaddha
  severity: high
  description: |
    Ensure that Amazon EKS node groups are configured with appropriate remote access settings to maintain security and enable necessary administrative access.
  impact: |
    Improper remote access configuration in EKS node groups can lead to security vulnerabilities or hinder necessary administrative access, potentially affecting cluster management and troubleshooting capabilities.
  remediation: |
    Configure remote access settings for EKS node groups by specifying appropriate SSH key pairs and source security groups to enable secure administrative access while maintaining security best practices.
  reference:
    - https://www.trendmicro.com/cloudoneconformity/knowledge-base/aws/EKS/eks-node-group-remote-access.html
    - https://docs.aws.amazon.com/eks/latest/userguide/launch-templates.html
  tags: cloud,devops,aws,amazon,eks,aws-cloud-config

variables:
  region: "us-east-1"

flow: |
  code(1)
  for(let clusterName of iterate(template.clusters)){
    set("cluster", clusterName)
    code(2)
    for(let nodegroupName of iterate(template.nodegroups)){
      set("nodegroup", nodegroupName)
      code(3)
    }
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
      aws eks list-nodegroups --cluster-name $cluster --region $region --query 'nodegroups[]' --output json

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
      aws eks describe-nodegroup --cluster-name $cluster --nodegroup-name $nodegroup --region $region --query 'nodegroup.remoteAccess' --output json

    matchers-condition: and
    matchers:
      - type: regex
        regex:
          - '.*'

      - type: word
        words:
          - "null"
        negative: true

    extractors:
      - type: dsl
        dsl:
          - '"EKS node group " + nodegroup + " in cluster " + cluster + " does not have remote access configured"'
# digest: 4a0a0047304502203d6f07c68d09531799f475c104159760b6ff871908abe6318495c472fcf12e75022100d887a58f8de4bf9665e832ed1af966ae0c186a2afe1f1749c1912bba4b308266:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_eks-node-group-remote-access-eks-node-group-remote-access-configuration.yaml`](../../pocs/2025/2025_eks-node-group-remote-access-eks-node-group-remote-access-configuration.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/eks/eks-node-group-remote-access.yaml
- https://docs.aws.amazon.com/eks/latest/APIReference/API_RemoteAccessConfig.html
- https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-eks-nodegroup-remoteaccess.html
- https://docs.datadoghq.com/security/code_security/iac_security/iac_rules/cloudformation/aws/eks_node_group_remote_access/
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/EKS/eks-node-group-remote-access.html
- https://www.binadox.com/blog/binadox-article-eks-node-group-remote-access/
- https://registry.terraform.io/providers/hashicorp/aws/latest/docs/resources/eks_node_group
- https://discuss.hashicorp.com/t/remote-access-not-working-for-eks-node-groups/53194
