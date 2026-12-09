---
title: 'elb-delete-protection-disabled: ELB Delete Protection - Disabled'
cve: ''
severity: 中危
type: ''
vendor: ''
product: ELB
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/elb/elb-delete-protection-disabled.yaml
biupoc_url: https://poc.biu.life/ti/KT78fmvjx7JbnG9n809iI2GlavuuB45R-CKc3tai5slNdU6IB9jNCDGa6rBz5DEgf13CJdsDtz6DUPyG7tcaNIBi-EG6oHUd
references:
- https://docs.aws.amazon.com/config/latest/developerguide/elb-deletion-protection-enabled.html
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/ELBv2/deletion-protection.html
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/aws-policies/aws-general-policies/bc-aws-networking-62
- https://docs.aws.amazon.com/elasticloadbalancing/latest/application/load-balancer-delete.html
- https://support.icompaas.com/support/solutions/articles/62000233506-ensure-elastic-load-balancers-have-deletion-protection-enabled
- https://www.gremlin.com/blog/how-to-prevent-accidental-aws-elb-load-balancer-deletions
- https://cloud-kb.sentinelone.com/elb-deletion-protection-not-configured
- https://docs.aws.amazon.com/elasticloadbalancing/latest/network/edit-load-balancer-attributes.html
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.1
---

# elb-delete-protection-disabled: ELB Delete Protection - Disabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/KT78fmvjx7JbnG9n809iI2GlavuuB45R-CKc3tai5slNdU6IB9jNCDGa6rBz5DEgf13CJdsDtz6DUPyG7tcaNIBi-EG6oHUd) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：ELB
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that Deletion Protection safety feature is enabled for your Amazon Gateway Load Balancers (GWLBs) in order to protect the load balancers from being accidentally deleted.

## PoC

```yaml
id: elb-delete-protection-disabled

info:
  name: ELB Delete Protection - Disabled
  author: DhiyaneshDK
  severity: medium
  description: |
    Ensure that Deletion Protection safety feature is enabled for your Amazon Gateway Load Balancers (GWLBs) in order to protect the load balancers from being accidentally deleted.
  impact: |
    Disabling delete protection on an Elastic Load Balancer (ELB) increases the risk of accidental or intentional deletion of the load balancer.
  remediation: |
    Enable Server-Side Encryption (SSE) on the queue to protect sensitive data by encrypting it at rest using AWS KMS.
  reference:
    - https://www.trendmicro.com/cloudoneconformity-staging/knowledge-base/aws/ELBv2/enable-gwlb-deletion-protection.html
    - https://awscli.amazonaws.com/v2/documentation/api/latest/reference/elbv2/index.html
  tags: cloud, devops, aws, amazon, elb, aws-cloud-config

variables:
  region: "us-west-2"

flow: |
  code(1)
  for (let LoadBalancer of iterate(template.loadbalancers)) {
    set("loadbalancer", LoadBalancer)
    code(2)
  }

self-contained: true

code:
  - engine:
      - sh
      - bash
    source: |
      aws elbv2 describe-load-balancers --region $region --query 'LoadBalancers[*].LoadBalancerArn' --output json

    extractors:
      - type: json
        name: loadbalancers
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash

    source: |
      aws elbv2 describe-load-balancer-attributes --region $region --load-balancer-arn $loadbalancer --query 'Attributes[?(Key == `deletion_protection.enabled`)].Value | []'

    matchers:
      - type: word
        words:
          - '"false"'

    extractors:
      - type: dsl
        dsl:
          - '"ELB Delete Protection " + loadbalancer + " is Disabled"'
# digest: 490a00463044022044df88935f4a42ed24a3c066e3532b576a935efe863199fe2fc70871fd6df42702207776a28bee65b76eda99797d26f07325da26bf4a03ad9c35823c98a743831b30:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_elb-delete-protection-disabled-elb-delete-protection-disabled.yaml`](../../pocs/2025/2025_elb-delete-protection-disabled-elb-delete-protection-disabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/elb/elb-delete-protection-disabled.yaml
- https://docs.aws.amazon.com/config/latest/developerguide/elb-deletion-protection-enabled.html
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/ELBv2/deletion-protection.html
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/aws-policies/aws-general-policies/bc-aws-networking-62
- https://docs.aws.amazon.com/elasticloadbalancing/latest/application/load-balancer-delete.html
- https://support.icompaas.com/support/solutions/articles/62000233506-ensure-elastic-load-balancers-have-deletion-protection-enabled
- https://www.gremlin.com/blog/how-to-prevent-accidental-aws-elb-load-balancer-deletions
- https://cloud-kb.sentinelone.com/elb-deletion-protection-not-configured
- https://docs.aws.amazon.com/elasticloadbalancing/latest/network/edit-load-balancer-attributes.html
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.1
