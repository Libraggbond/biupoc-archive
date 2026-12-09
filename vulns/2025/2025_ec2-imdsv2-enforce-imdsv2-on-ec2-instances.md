---
title: 'ec2-imdsv2: Enforce IMDSv2 on EC2 Instances'
cve: ''
severity: 中危
type: ''
vendor: ''
product: EC2 Instance Metadata Service v2
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/ec2/ec2-imdsv2.yaml
biupoc_url: https://poc.biu.life/ti/wF42FMMbb5y31NvZUzG5FY7d41HJ77U8VFMrQqYC6-UFjI_oN-l5yC-aUBqf1vvG1qgbAtKyHCWzGnY8aga76cLR6w
references:
- https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/configuring-IMDS-new-instances.html
- https://repost.aws/knowledge-center/ssm-ec2-enforce-imdsv2
- https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/configuring-IMDS-existing-instances.html
- https://builder.aws.com/content/35ywRq5yAbh6pmljfgtkc2HyJQo/enforcing-imdsv2-with-service-control-policies-building-defense-in-depth
- https://medium.com/@akeshpatil/enhance-aws-account-security-enforcing-imdsv2-for-launching-ec2-instances-safely-4b2667fed17f
- https://docs.netapp.com/us-en/console-setup-admin/task-require-imdsv2.html
- https://stackoverflow.com/questions/79090945/how-can-i-enable-imdsv2-by-default-for-all-new-instances-that-i-launch-in-my-acc
- https://docs.databricks.com/aws/en/admin/cloud-configurations/aws/imdsv2
- https://aws.amazon.com/blogs/security/get-the-full-benefits-of-imdsv2-and-disable-imdsv1-across-your-aws-infrastructure/
- https://docs.aws.amazon.com/config/latest/developerguide/ec2-imdsv2-check.html
- https://hub.guardrails.turbot.com/policy-packs/aws_ec2_enforce_imdsv2_for_instances
---

# ec2-imdsv2: Enforce IMDSv2 on EC2 Instances

> 数据来源：[BiuPoC](https://poc.biu.life/ti/wF42FMMbb5y31NvZUzG5FY7d41HJ77U8VFMrQqYC6-UFjI_oN-l5yC-aUBqf1vvG1qgbAtKyHCWzGnY8aga76cLR6w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：EC2 Instance Metadata Service v2
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure all EC2 instances use Instance Metadata Service Version 2 (IMDSv2) for enhanced security when requesting instance metadata, protecting against certain types of attacks that target the older version, IMDSv1.

## PoC

```yaml
id: ec2-imdsv2
info:
  name: Enforce IMDSv2 on EC2 Instances
  author: princechaddha
  severity: medium
  description: |
    Ensure all EC2 instances use Instance Metadata Service Version 2 (IMDSv2) for enhanced security when requesting instance metadata, protecting against certain types of attacks that target the older version, IMDSv1.
  impact: |
    Using IMDSv1 can expose EC2 instances to server-side request forgery (SSRF) attacks, potentially allowing attackers to access sensitive instance metadata.
  remediation: |
    Modify the EC2 instance metadata options to set `HttpTokens` to `required`, enforcing the use of IMDSv2. This can be done via the AWS Management Console, CLI, or EC2 API.
  reference:
    - https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/configuring-instance-metadata-service.html
  metadata:
    max-request: 2
  tags: cloud,devops,aws,amazon,ec2,aws-cloud-config
variables:
  region: "us-east-1"

flow: |
  code(1)
  for(let InstancesName of iterate(template.instances)){
    set("ec2instance", InstancesName)
    code(2)
  }

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: |
      aws ec2 describe-instances --region $region --output table --query 'Reservations[*].Instances[*].InstanceId' --output json

    extractors:
      - type: json
        name: instances
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
         aws ec2 describe-instances --region $region --instance-ids $ec2instance --query 'Reservations[*].Instances[*].MetadataOptions.HttpTokens[]'
    matchers:
      - type: word
        words:
          - "optional"

    extractors:
      - type: dsl
        dsl:
          - 'ami + " is publically shared"'
# digest: 4b0a00483046022100ed32122c0c343a1bb2a451e86a01a7bed4de98d4b7912c4b127fb6d4d13c447e022100e0016e38a2488e93c0900e056f3fb2528a51ba8663e130710729c396f4784bdb:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_ec2-imdsv2-enforce-imdsv2-on-ec2-instances.yaml`](../../pocs/2025/2025_ec2-imdsv2-enforce-imdsv2-on-ec2-instances.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/ec2/ec2-imdsv2.yaml
- https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/configuring-IMDS-new-instances.html
- https://repost.aws/knowledge-center/ssm-ec2-enforce-imdsv2
- https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/configuring-IMDS-existing-instances.html
- https://builder.aws.com/content/35ywRq5yAbh6pmljfgtkc2HyJQo/enforcing-imdsv2-with-service-control-policies-building-defense-in-depth
- https://medium.com/@akeshpatil/enhance-aws-account-security-enforcing-imdsv2-for-launching-ec2-instances-safely-4b2667fed17f
- https://docs.netapp.com/us-en/console-setup-admin/task-require-imdsv2.html
- https://stackoverflow.com/questions/79090945/how-can-i-enable-imdsv2-by-default-for-all-new-instances-that-i-launch-in-my-acc
- https://docs.databricks.com/aws/en/admin/cloud-configurations/aws/imdsv2
- https://aws.amazon.com/blogs/security/get-the-full-benefits-of-imdsv2-and-disable-imdsv1-across-your-aws-infrastructure/
- https://docs.aws.amazon.com/config/latest/developerguide/ec2-imdsv2-check.html
- https://hub.guardrails.turbot.com/policy-packs/aws_ec2_enforce_imdsv2_for_instances
