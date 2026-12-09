---
title: 's3-bucket-key: S3 Bucket Key not enabled'
cve: ''
severity: 中危
type: ''
vendor: ''
product: S3 Bucket Key
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/s3/s3-bucket-key.yaml
biupoc_url: https://poc.biu.life/ti/-BPDfSsEkBxqrvd-XChyxG6z1jBAFPNjBO0bglCjTjlPjMRSmfcAUEkTFkMrteegPyouHY7Lq9Jcvh6K
references:
- https://docs.aws.amazon.com/AmazonS3/latest/userguide/configuring-bucket-key.html
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/S3/configure-s3-bucket-keys.html
- https://repost.aws/questions/QUNfHSIoUZQru2sxvaoPEdyQ/enable-bucket-key-with-sse-s3
- https://itnext.io/amazon-s3-bucket-key-learning-the-importance-by-a-mistake-c53cac510093
- https://serverfault.com/questions/1109509/why-would-anyone-disable-s3-kms-bucket-key-option
- https://github.com/aws/aws-cdk/issues/31982
- https://stackoverflow.com/questions/65291066/aws-s3-bucket-key-enabled
- https://docs.aws.amazon.com/AmazonS3/latest/userguide/batch-ops-copy-example-bucket-key.html
- https://www.plerion.com/blog/s3-bucket-encryption-doesnt-work-the-way-you-think-it-works
- https://github.com/cloud-custodian/cloud-custodian/issues/9543
---

# s3-bucket-key: S3 Bucket Key not enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/-BPDfSsEkBxqrvd-XChyxG6z1jBAFPNjBO0bglCjTjlPjMRSmfcAUEkTFkMrteegPyouHY7Lq9Jcvh6K) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：S3 Bucket Key
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

This template verifies if Amazon S3 buckets have bucket keys enabled to optimize the cost of AWS Key Management Service (SSE-KMS) for server-side encryption

## PoC

```yaml
id: s3-bucket-key
info:
  name: S3 Bucket Key not enabled
  author: princechaddha
  severity: medium
  description: |
    This template verifies if Amazon S3 buckets have bucket keys enabled to optimize the cost of AWS Key Management Service (SSE-KMS) for server-side encryption
  reference:
    - https://docs.aws.amazon.com/AmazonS3/latest/userguide/manage-versioning-examples.html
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
        aws s3api get-bucket-encryption --bucket cc-prod-log-bucket --query 'ServerSideEncryptionConfiguration.Rules[?ApplyServerSideEncryptionByDefault.SSEAlgorithm==`aws:kms`].BucketKeyEnabled'

    matchers:
      - type: word
        words:
          - false

    extractors:
      - type: dsl
        dsl:
          - '"Key is not enabled for S3 Bucket " + bucket'
# digest: 4b0a0048304602210083308c84907782cf3348c4fff3389776781332c7deba89a75342b2e764f38c08022100ee305e64ec5617a08240d14705ceaeadaa3bafb59ffc8108c9b668423b5bb25a:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_s3-bucket-key-s3-bucket-key-not-enabled.yaml`](../../pocs/2025/2025_s3-bucket-key-s3-bucket-key-not-enabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/s3/s3-bucket-key.yaml
- https://docs.aws.amazon.com/AmazonS3/latest/userguide/configuring-bucket-key.html
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/S3/configure-s3-bucket-keys.html
- https://repost.aws/questions/QUNfHSIoUZQru2sxvaoPEdyQ/enable-bucket-key-with-sse-s3
- https://itnext.io/amazon-s3-bucket-key-learning-the-importance-by-a-mistake-c53cac510093
- https://serverfault.com/questions/1109509/why-would-anyone-disable-s3-kms-bucket-key-option
- https://github.com/aws/aws-cdk/issues/31982
- https://stackoverflow.com/questions/65291066/aws-s3-bucket-key-enabled
- https://docs.aws.amazon.com/AmazonS3/latest/userguide/batch-ops-copy-example-bucket-key.html
- https://www.plerion.com/blog/s3-bucket-encryption-doesnt-work-the-way-you-think-it-works
- https://github.com/cloud-custodian/cloud-custodian/issues/9543
