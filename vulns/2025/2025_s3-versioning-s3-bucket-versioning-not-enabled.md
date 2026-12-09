---
title: 's3-versioning: S3 Bucket Versioning not Enabled'
cve: ''
severity: 低危
type: ''
vendor: ''
product: S3
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/s3/s3-versioning.yaml
biupoc_url: https://poc.biu.life/ti/G-G1h9mmvQhnUy3h00A47T09uo49BHgUUDFT7EvrlJ34hMZcTgLIdAAu5EPdPus54nhjTqYnQ9sEsWj6eH5GyA
references:
- https://docs.aws.amazon.com/AmazonS3/latest/userguide/manage-versioning-examples.html
- https://serverfault.com/questions/765972/any-way-to-enable-amazon-s3-versioning-for-existing-objects
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/aws-policies/s3-policies/s3-16-enable-versioning
- https://stackoverflow.com/questions/72606861/aws-how-to-enable-bucket-versioning-on-a-specific-folder-of-the-bucket
- https://repost.aws/questions/QUdBctTtPQRdy2f8ahgPTSKA/how-to-enable-versioning-for-an-s3-bucket-using-cloudformation
- https://oneuptime.com/blog/post/2026-02-12-enable-s3-bucket-versioning/view
- https://docs.aws.amazon.com/AmazonS3/latest/userguide/troubleshooting-versioning.html
- https://www.nops.io/s3-003-disabled-bucket-versioning/
- https://github.com/semgrep/semgrep-rules/issues/3497
---

# s3-versioning: S3 Bucket Versioning not Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/G-G1h9mmvQhnUy3h00A47T09uo49BHgUUDFT7EvrlJ34hMZcTgLIdAAu5EPdPus54nhjTqYnQ9sEsWj6eH5GyA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：S3
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Verifies that Amazon S3 buckets have object versioning enabled, providing a safeguard for recovering overwritten or deleted objects

## PoC

```yaml
id: s3-versioning
info:
  name: S3 Bucket Versioning not Enabled
  author: princechaddha
  severity: low
  description: |
    Verifies that Amazon S3 buckets have object versioning enabled, providing a safeguard for recovering overwritten or deleted objects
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
        aws s3api get-bucket-versioning --bucket $bucket --query 'Status'

    matchers:
      - type: word
        words:
          - "null"
          - "Suspended"

    extractors:
      - type: dsl
        dsl:
          - '"Versioning is not enabled for S3 Bucket " + bucket'
# digest: 4b0a00483046022100a74b2b0fc719e85dc4f0eecfdcb547ce2010549e0b2f59604b1b25d880a1b945022100efac9d12807b1be9182827d7d24700caa711b875b12f67a9a147458c4d2d9715:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_s3-versioning-s3-bucket-versioning-not-enabled.yaml`](../../pocs/2025/2025_s3-versioning-s3-bucket-versioning-not-enabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/s3/s3-versioning.yaml
- https://docs.aws.amazon.com/AmazonS3/latest/userguide/manage-versioning-examples.html
- https://serverfault.com/questions/765972/any-way-to-enable-amazon-s3-versioning-for-existing-objects
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/aws-policies/s3-policies/s3-16-enable-versioning
- https://stackoverflow.com/questions/72606861/aws-how-to-enable-bucket-versioning-on-a-specific-folder-of-the-bucket
- https://repost.aws/questions/QUdBctTtPQRdy2f8ahgPTSKA/how-to-enable-versioning-for-an-s3-bucket-using-cloudformation
- https://oneuptime.com/blog/post/2026-02-12-enable-s3-bucket-versioning/view
- https://docs.aws.amazon.com/AmazonS3/latest/userguide/troubleshooting-versioning.html
- https://www.nops.io/s3-003-disabled-bucket-versioning/
- https://github.com/semgrep/semgrep-rules/issues/3497
