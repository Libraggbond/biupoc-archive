---
title: 's3-object-lock-not-enabled: CloudTrail S3 Object Lock'
cve: ''
severity: 中危
type: ''
vendor: ''
product: CloudTrail S3 Object Lock
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/cloudtrail/s3-object-lock-not-enabled.yaml
biupoc_url: https://poc.biu.life/ti/w2XEnwA3Hdvr8wHPE3mC4Ok_zHBPS4raEhJ7998JrvSrUCIZRqitsPFt6gjTI-cyi7BlH4tnujL4AQpuru4Wt7hf1SnwaskgaA
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/cloudtrail/s3-object-lock-not-enabled.yaml
- https://www.stream.security/rules/ensure-that-s3-buckets-associated-with-cloudtrail-trails-have-object-lock-feature-enabled
- https://www.reddit.com/r/aws/comments/1mjym2h/control_tower_and_cloudtrail_logs_with_s3_object/
- https://aws.plainenglish.io/how-s3-object-lock-affects-the-aws-config-aws-cloudtrail-and-aws-control-tower-af38f30318c2
- https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lock-configure.html
- https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lock.html
---

# s3-object-lock-not-enabled: CloudTrail S3 Object Lock

> 数据来源：[BiuPoC](https://poc.biu.life/ti/w2XEnwA3Hdvr8wHPE3mC4Ok_zHBPS4raEhJ7998JrvSrUCIZRqitsPFt6gjTI-cyi7BlH4tnujL4AQpuru4Wt7hf1SnwaskgaA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：CloudTrail S3 Object Lock
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure Amazon CloudTrail S3 buckets have Object Lock enabled to prevent log deletion and ensure regulatory compliance.

## PoC

```yaml
id: s3-object-lock-not-enabled
info:
  name: CloudTrail S3 Object Lock
  author: princechaddha
  severity: medium
  description: |
    Ensure Amazon CloudTrail S3 buckets have Object Lock enabled to prevent log deletion and ensure regulatory compliance.
  impact: |
    Without Object Lock, S3 objects such as CloudTrail logs can be deleted, compromising audit trails and violating compliance requirements.
  remediation: |
    Enable S3 Object Lock in Governance mode with a retention period that meets your compliance requirements for CloudTrail S3 buckets.
  reference:
    - https://docs.aws.amazon.com/AmazonS3/latest/dev/object-lock-overview.html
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
      aws s3api get-object-lock-configuration --bucket $bucket --query 'ObjectLockConfiguration.ObjectLockEnabled' --output json

    matchers:
      - type: word
        part: code_3_stderr
        words:
          - 'ObjectLockConfigurationNotFoundError'

    extractors:
      - type: dsl
        dsl:
          - '"The Object Lock feature is not enabled for the S3 bucket associated with the CloudTrail trail " + trail'
# digest: 4a0a0047304502206a9bee19bdcefd4c05c149a0aa0da4c07b77a768fb208897687b8e3c92425e510221008e6b2c80c6e79734c084560ad8640df0b977475c6561d4958bf7219e1a6d3fc7:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_s3-object-lock-not-enabled-cloudtrail-s3-object-lock.yaml`](../../pocs/2025/2025_s3-object-lock-not-enabled-cloudtrail-s3-object-lock.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/cloudtrail/s3-object-lock-not-enabled.yaml
- https://www.stream.security/rules/ensure-that-s3-buckets-associated-with-cloudtrail-trails-have-object-lock-feature-enabled
- https://www.reddit.com/r/aws/comments/1mjym2h/control_tower_and_cloudtrail_logs_with_s3_object/
- https://aws.plainenglish.io/how-s3-object-lock-affects-the-aws-config-aws-cloudtrail-and-aws-control-tower-af38f30318c2
- https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lock-configure.html
- https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lock.html
