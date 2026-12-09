---
title: 'cloudtrail-logs-not-encrypted: CloudTrail Logs Not Encrypted'
cve: ''
severity: 中危
type: ''
vendor: ''
product: cloudtrail
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/cloudtrail/cloudtrail-logs-not-encrypted.yaml
biupoc_url: https://poc.biu.life/ti/mxpXfNE_krfgURjTK9SqZ_JMPBJhayomtU-RLlRuA6MJZM2dJUzbAyao_i33mXtFTmLM_QghRujMOHiGvLCUP8hcMHqPFedE
references:
- https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-log-file-encryption-cli.html
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/aws-policies/aws-logging-policies/logging-7
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/CloudTrail/cloudtrail-logs-encrypted.html
- https://docs.aws.amazon.com/awscloudtrail/latest/userguide/encrypting-cloudtrail-log-files-with-aws-kms.html
- https://repost.aws/questions/QU07uQ69r2Sg2SSeyYZD0okg/encrypt-cloudtrail-logs-via-control-tower
- https://kirkpatrickprice.com/blog/cloud-security-blog/aws-cloudtrail-logs/
- https://www.plerion.com/cloud-knowledge-base/ensure-cloudtrail-logs-are-encrypted-at-rest-using-kms-cmks
- https://docs.datadoghq.com/security/default_rules/yg4-3in-tkd/
- https://help.drata.com/en/articles/9828725-test-222-aws-cloudtrail-logs-encrypted
- https://stackoverflow.com/questions/74848026/is-cloudtrail-encryption-to-a-s3-bucket-with-encryption-overdoing-it
- https://docs.kics.io/2.1.3-integrations/queries/ansible-queries/aws/f5587077-3f57-4370-9b4e-4eb5b1bac85b/
- https://aquasecurity.github.io/tfsec/v1.6.2/checks/aws/cloudtrail/enable-at-rest-encryption/
- https://dev.to/aws-builders/encrypt-cloudtrail-logs-with-multi-region-key-with-terraform-1hln
- https://repost.aws/knowledge-center/cloudtrail-encryption-permission-errors
- https://docs.aws.amazon.com/prescriptive-guidance/latest/encryption-best-practices/cloudtrail.html
---

# cloudtrail-logs-not-encrypted: CloudTrail Logs Not Encrypted

> 数据来源：[BiuPoC](https://poc.biu.life/ti/mxpXfNE_krfgURjTK9SqZ_JMPBJhayomtU-RLlRuA6MJZM2dJUzbAyao_i33mXtFTmLM_QghRujMOHiGvLCUP8hcMHqPFedE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：cloudtrail
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure Amazon CloudTrail logs are encrypted at rest using AWS Key Management Service (KMS) to secure log data.

## PoC

```yaml
id: cloudtrail-logs-not-encrypted
info:
  name: CloudTrail Logs Not Encrypted
  author: princechaddha
  severity: medium
  description: |
    Ensure Amazon CloudTrail logs are encrypted at rest using AWS Key Management Service (KMS) to secure log data.
  impact: |
    Non-encrypted CloudTrail logs pose a risk of unauthorized access, compromising the integrity and confidentiality of log data.
  remediation: |
    Enable Server-Side Encryption (SSE) for CloudTrail logs using an AWS KMS key through the CloudTrail console or AWS CLI.
  reference:
    - https://docs.aws.amazon.com/awscloudtrail/latest/userguide/encrypting-cloudtrail-log-files-with-aws-kms.html
  metadata:
    max-request: 2
  tags: cloud,devops,aws,amazon,cloudtrail,aws-cloud-config
variables:
  region: "us-east-1"

flow: |
  code(1)
  for(let CloudTrail of iterate(template.cloudtrailname)){
    set("trail", CloudTrail)
    set("region", template.trailregion)
    code(2)
  }

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: |
      aws cloudtrail list-trails --region $region --query 'Trails[*].[Name, HomeRegion]' --output json

    extractors:
      - type: json
        name: cloudtrailname
        internal: true
        json:
          - '.[] | .[0]'

      - type: json
        name: trailregion
        internal: true
        json:
          - '.[] | .[1]'

  - engine:
      - sh
      - bash
    source: |
         aws cloudtrail describe-trails --region $region --trail-name-list $trail --query 'trailList[*].KmsKeyId'

    matchers:
      - type: word
        words:
          - "[]"

    extractors:
      - type: dsl
        dsl:
          - '"CloudTrail trail " + trail + " is not configured to encrypt log files using SSE-KMS encryption"'
# digest: 4a0a0047304502205431dba97a21f5853b99739cb31114a978e5cce863034217b4dd523e67d4cb9d022100b809d1b226bffa89d8a592b2f08cd1063512e36b200cb911f11899a60a81d56d:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_cloudtrail-logs-not-encrypted-cloudtrail-logs-not-encrypted.yaml`](../../pocs/2025/2025_cloudtrail-logs-not-encrypted-cloudtrail-logs-not-encrypted.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/cloudtrail/cloudtrail-logs-not-encrypted.yaml
- https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-log-file-encryption-cli.html
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/aws-policies/aws-logging-policies/logging-7
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/CloudTrail/cloudtrail-logs-encrypted.html
- https://docs.aws.amazon.com/awscloudtrail/latest/userguide/encrypting-cloudtrail-log-files-with-aws-kms.html
- https://repost.aws/questions/QU07uQ69r2Sg2SSeyYZD0okg/encrypt-cloudtrail-logs-via-control-tower
- https://kirkpatrickprice.com/blog/cloud-security-blog/aws-cloudtrail-logs/
- https://www.plerion.com/cloud-knowledge-base/ensure-cloudtrail-logs-are-encrypted-at-rest-using-kms-cmks
- https://docs.datadoghq.com/security/default_rules/yg4-3in-tkd/
- https://help.drata.com/en/articles/9828725-test-222-aws-cloudtrail-logs-encrypted
- https://stackoverflow.com/questions/74848026/is-cloudtrail-encryption-to-a-s3-bucket-with-encryption-overdoing-it
- https://docs.kics.io/2.1.3-integrations/queries/ansible-queries/aws/f5587077-3f57-4370-9b4e-4eb5b1bac85b/
- https://aquasecurity.github.io/tfsec/v1.6.2/checks/aws/cloudtrail/enable-at-rest-encryption/
- https://dev.to/aws-builders/encrypt-cloudtrail-logs-with-multi-region-key-with-terraform-1hln
- https://repost.aws/knowledge-center/cloudtrail-encryption-permission-errors
- https://docs.aws.amazon.com/prescriptive-guidance/latest/encryption-best-practices/cloudtrail.html
