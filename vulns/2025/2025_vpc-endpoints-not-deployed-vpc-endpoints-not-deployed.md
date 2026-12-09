---
title: 'vpc-endpoints-not-deployed: VPC Endpoints Not Deployed'
cve: ''
severity: 中危
type: ''
vendor: ''
product: VPC
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/vpc/vpc-endpoints-not-deployed.yaml
biupoc_url: https://poc.biu.life/ti/tc_rug7YLHDC3RcX1-6fB3KQWRQBcEVw1LhVAFLFJp1VO_CiGDYTshuq2gvGwURvdFeihZ4bEhNoN8qczZJHTgVc
references:
- https://mygit.osfipin.com/release/152181209
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/vpc/vpc-endpoints-not-deployed.yaml
- https://medium.com/cloud-security/troubleshooting-vpc-endpoints-abf4cf05f1ef
- https://repost.aws/knowledge-center/connect-endpoint-service-vpc
- https://stackoverflow.com/questions/77592710/aws-vpc-endpoints-not-functioning
- https://docs.aws.amazon.com/vpc/latest/privatelink/create-interface-endpoint.html
- https://www.reddit.com/r/aws/comments/tb9xr6/vpc_endpoints_not_working/
- https://orca.security/resources/blog/amazon-ec2-instance-is-not-configured-to-use-vpc-endpoints/
---

# vpc-endpoints-not-deployed: VPC Endpoints Not Deployed

> 数据来源：[BiuPoC](https://poc.biu.life/ti/tc_rug7YLHDC3RcX1-6fB3KQWRQBcEVw1LhVAFLFJp1VO_CiGDYTshuq2gvGwURvdFeihZ4bEhNoN8qczZJHTgVc) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：VPC
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensures VPC endpoints are utilized for secure AWS service connectivity without needing an Internet Gateway, enhancing network security and efficiency.

## PoC

```yaml
id: vpc-endpoints-not-deployed
info:
  name: VPC Endpoints Not Deployed
  author: princechaddha
  severity: medium
  description: |
    Ensures VPC endpoints are utilized for secure AWS service connectivity without needing an Internet Gateway, enhancing network security and efficiency.
  impact: |
    Avoids data exposure and reduces bandwidth use by ensuring AWS traffic remains within the AWS network, without public IP requirements for EC2 instances.
  remediation: |
    Implement VPC endpoints for supported AWS services to secure and optimize connectivity within your VPC, minimizing external access risks.
  reference:
    - https://docs.aws.amazon.com/vpc/latest/userguide/vpc-endpoints.html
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
      aws ec2 describe-vpcs --region $region --query 'Vpcs[*].VpcId' --output json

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
         aws ec2 describe-vpc-endpoints --region $region --filters Name=vpc-id,Values=$vpc --query 'VpcEndpoints[*].VpcEndpointId'

    matchers:
      - type: word
        words:
          - "[]"

    extractors:
      - type: dsl
        dsl:
          - '"VPC Endpoints Not Deployed in the VPC network " + vpc'
# digest: 490a0046304402203edd538b4e37cb427dfca2c03d8187bdc1e32f6d9f1a31b46a354aceaadb5d1302203cd03dabc51041551d5f77ab984c38a578a3de71cb100ca85a60cb29f1fca583:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_vpc-endpoints-not-deployed-vpc-endpoints-not-deployed.yaml`](../../pocs/2025/2025_vpc-endpoints-not-deployed-vpc-endpoints-not-deployed.yaml)


## 参考链接

- https://mygit.osfipin.com/release/152181209
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/vpc/vpc-endpoints-not-deployed.yaml
- https://medium.com/cloud-security/troubleshooting-vpc-endpoints-abf4cf05f1ef
- https://repost.aws/knowledge-center/connect-endpoint-service-vpc
- https://stackoverflow.com/questions/77592710/aws-vpc-endpoints-not-functioning
- https://docs.aws.amazon.com/vpc/latest/privatelink/create-interface-endpoint.html
- https://www.reddit.com/r/aws/comments/tb9xr6/vpc_endpoints_not_working/
- https://orca.security/resources/blog/amazon-ec2-instance-is-not-configured-to-use-vpc-endpoints/
