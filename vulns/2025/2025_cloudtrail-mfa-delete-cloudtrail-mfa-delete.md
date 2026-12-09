---
title: 'cloudtrail-mfa-delete: CloudTrail MFA Delete'
cve: ''
severity: 高危
type: ''
vendor: ''
product: CloudTrail
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/cloudtrail/cloudtrail-mfa-delete.yaml
biupoc_url: https://poc.biu.life/ti/0HnWULWHSa_5lCruB4nWmxQPgI8xBxpP0hmMH3X6GzNFbqMmzJaTzaXCjsysc8xQSFEC0olhzTCAlWQ7
references:
- https://orca.security/resources/blog/cloudtrail-bucket-mfa-delete-is-disabled/
- https://www.binadox.com/blog/binadox-article-cloudtrail-bucket-mfa-delete-enabled/
- https://support.icompaas.com/support/solutions/articles/62000233454-ensure-the-s3-bucket-cloudtrail-bucket-requires-mfa-delete-
- https://www.intelligentdiscovery.io/controls/cloudtrail/cloudtrail-bucket-mfadelete
- https://www.stream.security/rules/ensure-cloudtrail-buckets-are-configured-to-use-mfa
- https://guides.spectralops.io/docs/d9_aws_log_16
- https://cloud-kb.sentinelone.com/cloudtrail-bucket-delete-policy-disabled
- https://docs.aws.amazon.com/AmazonS3/latest/userguide/MultiFactorAuthenticationDelete.html
- https://docs.aws.amazon.com/AmazonS3/latest/userguide/UsingMFADelete.html
- https://mygit.osfipin.com/release/152181209
---

# cloudtrail-mfa-delete: CloudTrail MFA Delete

> 数据来源：[BiuPoC](https://poc.biu.life/ti/0HnWULWHSa_5lCruB4nWmxQPgI8xBxpP0hmMH3X6GzNFbqMmzJaTzaXCjsysc8xQSFEC0olhzTCAlWQ7) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：CloudTrail
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure Amazon CloudTrail buckets have MFA Delete enabled to protect log file deletion.

## PoC

```yaml
id: cloudtrail-mfa-delete
info:
  name: CloudTrail MFA Delete
  author: princechaddha
  severity: high
  description: |
    Ensure Amazon CloudTrail buckets have MFA Delete enabled to protect log file deletion.
  impact: |
    Prevents unauthorized deletion of CloudTrail logs, enhancing security and compliance.
  remediation: |
    Enable MFA Delete on CloudTrail buckets via the S3 console or AWS CLI.
  reference:
    - https://docs.aws.amazon.com/AmazonS3/latest/userguide/MultiFactorAuthenticationDelete.html
  metadata:
    max-request: 3
  tags: cloud,devops,aws,amazon,s3,aws-cloud-config
variables:
  region: "ap-south-1"

flow: |
  code(1)
  for(let CloudTrail of iterate(template.cloudtrailname)){
    set("trail", CloudTrail)
    code(2)
    for(let BucketNames of iterate(template.buckets)){
      set("bucket", BucketNames)
      code(3)
    }
  }

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: |
      aws cloudtrail list-trails --region $region --query 'Trails[*].Name' --output json

    extractors:
      - type: json
        name: cloudtrailname
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
      aws cloudtrail describe-trails --region $region --trail-name-list $trail --query 'trailList[*].S3BucketName'

    extractors:
      - type: json
        name: buckets
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
      aws s3api get-bucket-versioning --bucket $bucket --query 'MFADelete'

    matchers:
      - type: word
        words:
          - 'null'

    extractors:
      - type: dsl
        dsl:
          - '"The MFA Delete feature is not enabled for the S3 bucket " + bucket + " associated with the CloudTrail " + trail'
# digest: 4a0a00473045022074bcc46953d45bd74975aabebd753202688f9d3774e1d44137f0eede82c5d7ea022100b701b86493ae07d3699f7a259c8e77374645f752be2923b83f33fbed7848ecee:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_cloudtrail-mfa-delete-cloudtrail-mfa-delete.yaml`](../../pocs/2025/2025_cloudtrail-mfa-delete-cloudtrail-mfa-delete.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/cloudtrail/cloudtrail-mfa-delete.yaml
- https://orca.security/resources/blog/cloudtrail-bucket-mfa-delete-is-disabled/
- https://www.binadox.com/blog/binadox-article-cloudtrail-bucket-mfa-delete-enabled/
- https://support.icompaas.com/support/solutions/articles/62000233454-ensure-the-s3-bucket-cloudtrail-bucket-requires-mfa-delete-
- https://www.intelligentdiscovery.io/controls/cloudtrail/cloudtrail-bucket-mfadelete
- https://www.stream.security/rules/ensure-cloudtrail-buckets-are-configured-to-use-mfa
- https://guides.spectralops.io/docs/d9_aws_log_16
- https://cloud-kb.sentinelone.com/cloudtrail-bucket-delete-policy-disabled
- https://docs.aws.amazon.com/AmazonS3/latest/userguide/MultiFactorAuthenticationDelete.html
- https://docs.aws.amazon.com/AmazonS3/latest/userguide/UsingMFADelete.html
- https://mygit.osfipin.com/release/152181209
