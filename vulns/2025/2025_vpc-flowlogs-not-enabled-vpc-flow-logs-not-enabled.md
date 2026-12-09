---
title: 'vpc-flowlogs-not-enabled: VPC Flow Logs Not Enabled'
cve: ''
severity: 低危
type: ''
vendor: ''
product: vpc-flow-logs
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/vpc/vpc-flowlogs-not-enabled.yaml
biupoc_url: https://poc.biu.life/ti/tZIpLvDwKfd1AF-ncRX5eS0T0M_tIbJEBuE8Fss-P0qn6Dqwjr6YdS6GRADMrdYNLoReCteWD-S-Um4AVNWU1uZ-bEw
references:
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/aws-policies/aws-logging-policies/logging-9-enable-vpc-flow-logging
- https://docs.aws.amazon.com/config/latest/developerguide/vpc-flow-logs-enabled.html
- https://docs.aws.amazon.com/vpc/latest/userguide/flow-logs-troubleshooting.html
- https://github.com/awslabs/landing-zone-accelerator-on-aws/issues/728
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/VPC/subnet-flow-logs-enabled.html
- https://orca.security/resources/blog/disabled-vpc-flow-logs/
- https://www.astuto.ai/blogs/vpc-flow-logs
- https://aws.amazon.com/blogs/mt/how-to-enable-vpc-flow-logs-automatically-using-aws-config-rules/
- https://docs.aws.amazon.com/systems-manager-automation-runbooks/latest/userguide/automation-aws-enable-vpc-flowlogs.html
- https://docs.aws.amazon.com/vpc/latest/userguide/flow-logs.html
---

# vpc-flowlogs-not-enabled: VPC Flow Logs Not Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/tZIpLvDwKfd1AF-ncRX5eS0T0M_tIbJEBuE8Fss-P0qn6Dqwjr6YdS6GRADMrdYNLoReCteWD-S-Um4AVNWU1uZ-bEw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：vpc-flow-logs
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensures Amazon VPC Flow Logs are enabled for tracking network traffic to and from VPCs, aiding in security and troubleshooting.

## PoC

```yaml
id: vpc-flowlogs-not-enabled
info:
  name: VPC Flow Logs Not Enabled
  author: princechaddha
  severity: low
  description: |
    Ensures Amazon VPC Flow Logs are enabled for tracking network traffic to and from VPCs, aiding in security and troubleshooting.
  impact: |
    Without VPC Flow Logs, detecting abnormal traffic patterns or breaches becomes difficult, increasing risk of undetected threats.
  remediation: |
    Enable VPC Flow Logs in the AWS Management Console under the VPC dashboard to collect data on IP traffic going to and from network interfaces in your VPC.
  reference:
    - https://docs.aws.amazon.com/vpc/latest/userguide/flow-logs.html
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
         aws ec2 describe-flow-logs --region $region --filter "Name=resource-id,Values=$vpc"

    matchers:
      - type: word
        words:
          - "[]"
        condition: and


    extractors:
      - type: dsl
        dsl:
          - '"Flow Logs feature is not enabled for the VPC " + vpc'
# digest: 4a0a004730450220705a6f82fc12aff1f8dec882596ee939a66cd28e670b1101e2928d36dd6affd1022100a15b552689f6ad866959316d7edd61a5df6df1718b6a4fab2113ca37363dee6e:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_vpc-flowlogs-not-enabled-vpc-flow-logs-not-enabled.yaml`](../../pocs/2025/2025_vpc-flowlogs-not-enabled-vpc-flow-logs-not-enabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/vpc/vpc-flowlogs-not-enabled.yaml
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/aws-policies/aws-logging-policies/logging-9-enable-vpc-flow-logging
- https://docs.aws.amazon.com/config/latest/developerguide/vpc-flow-logs-enabled.html
- https://docs.aws.amazon.com/vpc/latest/userguide/flow-logs-troubleshooting.html
- https://github.com/awslabs/landing-zone-accelerator-on-aws/issues/728
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/VPC/subnet-flow-logs-enabled.html
- https://orca.security/resources/blog/disabled-vpc-flow-logs/
- https://www.astuto.ai/blogs/vpc-flow-logs
- https://aws.amazon.com/blogs/mt/how-to-enable-vpc-flow-logs-automatically-using-aws-config-rules/
- https://docs.aws.amazon.com/systems-manager-automation-runbooks/latest/userguide/automation-aws-enable-vpc-flowlogs.html
- https://docs.aws.amazon.com/vpc/latest/userguide/flow-logs.html
