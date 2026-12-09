---
title: 'vpc-endpoint-exposed: Exposed VPC Endpoint'
cve: ''
severity: 中危
type: ''
vendor: ''
product: VPC Endpoint
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/vpc/vpc-endpoint-exposed.yaml
biupoc_url: https://poc.biu.life/ti/0NMtclfwWiEdBb-vz9MdIp7UXmr-hZuSvkPi-VhAL3AlQVSa0cD0wYqNJs06lPDLsBpv6rCcuY0
references:
- https://cloud-kb.sentinelone.com/vpc-endpoint-exposed
- https://avd.aquasec.com/misconfig/aws/ec2/vpc-endpoint-exposed/
- https://orca.security/resources/blog/vpc-endpoint-publicly-exposed/
- https://www.binadox.com/blog/binadox-article-endpoint-exposed/
- https://www.intelligentdiscovery.io/controls/vpc/aws-vpc-endpoints-exposed
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/VPC/
- https://jackiechen.blog/2020/08/26/endpoint-policies-for-gateway-endpoints/
---

# vpc-endpoint-exposed: Exposed VPC Endpoint

> 数据来源：[BiuPoC](https://poc.biu.life/ti/0NMtclfwWiEdBb-vz9MdIp7UXmr-hZuSvkPi-VhAL3AlQVSa0cD0wYqNJs06lPDLsBpv6rCcuY0) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：VPC Endpoint
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Identify and secure fully accessible Amazon VPC endpoints to prevent unauthorized access to AWS services.

## PoC

```yaml
id: vpc-endpoint-exposed
info:
  name: Exposed VPC Endpoint
  author: princechaddha
  severity: medium
  description: |
    Identify and secure fully accessible Amazon VPC endpoints to prevent unauthorized access to AWS services.
  impact: |
    Allows unrestricted access to AWS services via the exposed VPC endpoint, potentially leading to data leakage or unauthorized operations.
  remediation: |
    Update the VPC endpoint's policy to restrict access only to authorized entities and ensure all requests are signed.
  reference:
    - https://docs.aws.amazon.com/vpc/latest/userguide/vpc-endpoints-access.html
  metadata:
    max-request: 2
  tags: cloud,devops,aws,amazon,vpc,aws-cloud-config
variables:
  region: "us-east-1"

flow: |
  code(1)
  for(let VpcIds of iterate(template.VpcId)){
    set("vpc", VpcIds)
    code(2)
  }

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: |
      aws ec2 describe-vpc-endpoints --region $region --output table --query 'VpcEndpoints[*].VpcEndpointId' --output json

    extractors:
      - type: json
        name: VpcId
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
         aws ec2 describe-vpc-endpoints --region $region --vpc-endpoint-ids $vpc --query 'VpcEndpoints[*].PolicyDocument' --output json

    matchers-condition: and
    matchers:
      - type: word
        words:
          - '"AWS": "*"'
          - '"Principal": "*"'

      - type: word
        words:
          - "Condition"
        negative: true

    extractors:
      - type: dsl
        dsl:
          - '"VPC endpoints for " + vpc + "are exposed."'
# digest: 4a0a0047304502206b7f7ad65cafa7d576fe2fca2e7b7ea38dee4b9bdb02d18bfc4965cbe280ee5e022100f3b46231f12106be78517b440b8a0e42706cdbc9c0486736fe4578f364ec05a9:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_vpc-endpoint-exposed-exposed-vpc-endpoint.yaml`](../../pocs/2025/2025_vpc-endpoint-exposed-exposed-vpc-endpoint.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/vpc/vpc-endpoint-exposed.yaml
- https://cloud-kb.sentinelone.com/vpc-endpoint-exposed
- https://avd.aquasec.com/misconfig/aws/ec2/vpc-endpoint-exposed/
- https://orca.security/resources/blog/vpc-endpoint-publicly-exposed/
- https://www.binadox.com/blog/binadox-article-endpoint-exposed/
- https://www.intelligentdiscovery.io/controls/vpc/aws-vpc-endpoints-exposed
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/VPC/
- https://jackiechen.blog/2020/08/26/endpoint-policies-for-gateway-endpoints/
