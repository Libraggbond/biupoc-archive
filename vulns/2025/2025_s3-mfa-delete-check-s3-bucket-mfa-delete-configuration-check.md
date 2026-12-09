---
title: 's3-mfa-delete-check: S3 Bucket MFA Delete Configuration Check'
cve: ''
severity: 低危
type: ''
vendor: ''
product: s3
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/s3/s3-mfa-delete-check.yaml
biupoc_url: https://poc.biu.life/ti/bD02pgYu7aSX1tS7P3nR38RttDTNRzznjJzwq01nbHliF15BCt38u-b4xZopnq1Tz8FPlcUzcbgPGlSt4SHGRXyIKLdS0qZwGDfHyx-7WUk
references:
- https://docs.aws.amazon.com/AmazonS3/latest/userguide/MultiFactorAuthenticationDelete.html
- https://repost.aws/knowledge-center/s3-bucket-mfa-delete
- https://www.tenable.com/audits/items/CIS_Amazon_Web_Services_Foundations_v3.0.0_L2.audit:e3ba36256e673ddce4d863bdd5da6303
- https://docs.aws.amazon.com/AmazonS3/latest/userguide/UsingMFADelete.html
- https://mygit.osfipin.com/release/152181209
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/cloud/aws/s3/s3-mfa-delete-check.yaml
- https://dev.to/mostafamedhat1983/enable-s3-mfa-delete-using-aws-cli-a-simple-guide-4267
- https://www.cloudthat.com/resources/blog/a-guide-for-enabling-mfa-delete-for-amazon-s3-buckets
- https://support.icompaas.com/support/solutions/articles/62000233383-ensure-s3-bucket-mfa-delete-is-not-enabled
- https://www.scaler.com/topics/aws/s3-mfa-delete/
---

# s3-mfa-delete-check: S3 Bucket MFA Delete Configuration Check

> 数据来源：[BiuPoC](https://poc.biu.life/ti/bD02pgYu7aSX1tS7P3nR38RttDTNRzznjJzwq01nbHliF15BCt38u-b4xZopnq1Tz8FPlcUzcbgPGlSt4SHGRXyIKLdS0qZwGDfHyx-7WUk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：s3
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

This template verifies that Amazon S3 buckets are configured with Multi-Factor Authentication (MFA) Delete feature, ensuring enhanced protection against unauthorized deletion of versioned objects

## PoC

```yaml
id: s3-mfa-delete-check
info:
  name: S3 Bucket MFA Delete Configuration Check
  author: princechaddha
  severity: low
  description: |
    This template verifies that Amazon S3 buckets are configured with Multi-Factor Authentication (MFA) Delete feature, ensuring enhanced protection against unauthorized deletion of versioned objects
  reference:
    - https://docs.aws.amazon.com/cli/latest/reference/s3api/get-bucket-versioning.html
  metadata:
    max-request: 2
  tags: cloud,devops,aws,amazon,s3,aws-cloud-config

flow: |
  code(1)
  for(let bucketName of iterate(template.buckets)){
    set("bucket", bucketName)
    code(2)
  }

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: |
      aws s3api list-buckets --query 'Buckets[*].Name'

    extractors:
      - type: json # type of the extractor
        internal: true
        name: buckets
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
          - "null"

    extractors:
      - type: dsl
        dsl:
          - '"The S3 bucket " + bucket +" is not configured to use MFA Delete feature"'
# digest: 4a0a00473045022100d5124e78a9716e0b243c2c88d86321a1efcaedb33ac3d4a68932ee2f27f4dd5b02205de1474ee06f1eca0c0eb398856f67d224c3720077f8f460b4a5cfe6b743991d:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_s3-mfa-delete-check-s3-bucket-mfa-delete-configuration-check.yaml`](../../pocs/2025/2025_s3-mfa-delete-check-s3-bucket-mfa-delete-configuration-check.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/s3/s3-mfa-delete-check.yaml
- https://docs.aws.amazon.com/AmazonS3/latest/userguide/MultiFactorAuthenticationDelete.html
- https://repost.aws/knowledge-center/s3-bucket-mfa-delete
- https://www.tenable.com/audits/items/CIS_Amazon_Web_Services_Foundations_v3.0.0_L2.audit:e3ba36256e673ddce4d863bdd5da6303
- https://docs.aws.amazon.com/AmazonS3/latest/userguide/UsingMFADelete.html
- https://mygit.osfipin.com/release/152181209
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/cloud/aws/s3/s3-mfa-delete-check.yaml
- https://dev.to/mostafamedhat1983/enable-s3-mfa-delete-using-aws-cli-a-simple-guide-4267
- https://www.cloudthat.com/resources/blog/a-guide-for-enabling-mfa-delete-for-amazon-s3-buckets
- https://support.icompaas.com/support/solutions/articles/62000233383-ensure-s3-bucket-mfa-delete-is-not-enabled
- https://www.scaler.com/topics/aws/s3-mfa-delete/
