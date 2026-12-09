---
title: 'nat-gateway-use: Managed NAT Gateway Usage'
cve: ''
severity: 中危
type: ''
vendor: ''
product: Nat Gateway Use
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/vpc/nat-gateway-usage.yaml
biupoc_url: https://poc.biu.life/ti/HaxNtG8Cl1d6ohbceFON6ZkihmBivwwZSa6IoapfACnDVoX-vlNhrD5Vyu9b2uJXSPUcsLsw8D_fQKIp
references:
- https://docs.aws.amazon.com/vpc/latest/userguide/vpc-nat-gateway.html
- https://docs.aws.amazon.com/vpc/latest/userguide/nat-gateway-scenarios.html
- https://learn.microsoft.com/en-us/azure/nat-gateway/nat-overview
- https://www.kentik.com/kentipedia/nat-gateway/
- https://medium.com/aws-devops-simplified/understanding-aws-nat-gateway-a-deep-dive-into-network-address-translation-e613e91f5c47
- https://repost.aws/questions/QUuibeZLDnSmajtjKm1cAvEg/how-can-i-know-what-my-nat-gateway-consumption-is
- https://blog.ascendingdc.com/the-hidden-limitations-of-nat-gateways
- https://www.cloudoptimo.com/blog/comprehensive-guide-to-nat-gateway-configuration-use-cases-and-best-practices/
- https://www.reddit.com/r/aws/comments/wfoadx/whats_the_difference_between_using_a_managed_nat/
- https://www.kentik.com/blog/optimizing-aws-nat-gateway-usage/
---

# nat-gateway-use: Managed NAT Gateway Usage

> 数据来源：[BiuPoC](https://poc.biu.life/ti/HaxNtG8Cl1d6ohbceFON6ZkihmBivwwZSa6IoapfACnDVoX-vlNhrD5Vyu9b2uJXSPUcsLsw8D_fQKIp) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Nat Gateway Use
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure the use of Amazon Managed NAT Gateway for better availability and bandwidth in VPC networks instead of self-managed NAT instances.

## PoC

```yaml
id: nat-gateway-use
info:
  name: Managed NAT Gateway Usage
  author: princechaddha
  severity: medium
  description: |
    Ensure the use of Amazon Managed NAT Gateway for better availability and bandwidth in VPC networks instead of self-managed NAT instances.
  impact: |
    Using self-managed NAT instances can lead to single points of failure and potential bandwidth bottlenecks.
  remediation: |
    Replace NAT instances with Amazon Managed NAT Gateway to ensure high availability and scalability in your VPC network.
  reference:
    - https://docs.aws.amazon.com/vpc/latest/userguide/vpc-nat-gateway.html
  metadata:
    max-request: 2
  tags: cloud,devops,aws,amazon,vpc,aws-cloud-config
variables:
  region: "us-east-1"

flow: |
  code(1)
  for(let VPCIds of iterate(template.vpcid)){
    set("vpc", VPCIds)
    code(2)
  }

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: |
      aws ec2 describe-vpcs --region $region --query 'Vpcs[*].VpcId' --output json

    extractors:
      - type: json
        name: vpcid
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
         aws ec2 describe-nat-gateways --region $region --filter "Name=vpc-id,Values=$vpc" "Name=state,Values=available" --query 'NatGateways'

    matchers:
      - type: word
        words:
          - "[]"

    extractors:
      - type: dsl
        dsl:
          - 'vpc + " VPC is not using Managed NAT Gateways"'
# digest: 4a0a00473045022033924463ca3a49819ef3a786daa7e1529d24ad878c48b4282bf78a07c0dfd8d9022100caad07d20ef7d1885a9a3c3b06ab5472afb05d075bda5dde5371c879a9633f46:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_nat-gateway-use-managed-nat-gateway-usage.yaml`](../../pocs/2025/2025_nat-gateway-use-managed-nat-gateway-usage.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/vpc/nat-gateway-usage.yaml
- https://docs.aws.amazon.com/vpc/latest/userguide/vpc-nat-gateway.html
- https://docs.aws.amazon.com/vpc/latest/userguide/nat-gateway-scenarios.html
- https://learn.microsoft.com/en-us/azure/nat-gateway/nat-overview
- https://www.kentik.com/kentipedia/nat-gateway/
- https://medium.com/aws-devops-simplified/understanding-aws-nat-gateway-a-deep-dive-into-network-address-translation-e613e91f5c47
- https://repost.aws/questions/QUuibeZLDnSmajtjKm1cAvEg/how-can-i-know-what-my-nat-gateway-consumption-is
- https://blog.ascendingdc.com/the-hidden-limitations-of-nat-gateways
- https://www.cloudoptimo.com/blog/comprehensive-guide-to-nat-gateway-configuration-use-cases-and-best-practices/
- https://www.reddit.com/r/aws/comments/wfoadx/whats_the_difference_between_using_a_managed_nat/
- https://www.kentik.com/blog/optimizing-aws-nat-gateway-usage/
