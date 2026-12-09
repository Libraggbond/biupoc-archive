---
title: 's3-server-side-encryption: Server-Side Encryption on Amazon S3 Buckets'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Amazon S3
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/s3/s3-server-side-encryption.yaml
biupoc_url: https://poc.biu.life/ti/l7Tu6MT_w87RYNE5ShYWvVsy-n18i7SJZF5IUrOLCrblaIPfCN5SfOtrDgQkmGMkTcXKnQaIMdrvVHRfDKUMKMrL6UEj6ySn9yQ40mU6
references:
- https://docs.aws.amazon.com/AmazonS3/latest/userguide/serv-side-encryption.html
- https://docs.aws.amazon.com/AmazonS3/latest/userguide/UsingServerSideEncryption.html
- https://docs.aws.amazon.com/AmazonS3/latest/userguide/bucket-encryption.html
- https://cloudstoragesecurity.com/news/what-you-need-to-know-about-amazon-s3-automatic-encryption
- https://crishantha.medium.com/aws-s3-server-side-encryption-608d01231ce1
- https://aws.amazon.com/about-aws/whats-new/2025/11/amazon-s3-bucket-level-standardize-encryption-types/
- https://www.bitslovers.com/server-side-encryption-on-amazon-s3-a-comprehensive-guide/
- https://www.learnaws.org/2022/10/09/aws-s3-server-side-encryption/
- https://repost.aws/questions/QUdzIgyxIkSCC00MtfabGsuA/s3-server-side-encryption-settings
- https://oneuptime.com/blog/post/2026-02-12-server-side-encryption-s3-managed-keys-sse-s3/view
---

# s3-server-side-encryption: Server-Side Encryption on Amazon S3 Buckets

> 数据来源：[BiuPoC](https://poc.biu.life/ti/l7Tu6MT_w87RYNE5ShYWvVsy-n18i7SJZF5IUrOLCrblaIPfCN5SfOtrDgQkmGMkTcXKnQaIMdrvVHRfDKUMKMrL6UEj6ySn9yQ40mU6) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Amazon S3
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

This template verifies if Amazon S3 buckets have server-side encryption enabled for protecting sensitive content at rest, using either AWS S3-managed keys (SSE-S3) or AWS KMS-managed keys (SSE-KMS).

## PoC

```yaml
id: s3-server-side-encryption
info:
  name: Server-Side Encryption on Amazon S3 Buckets
  author: princechaddha
  severity: high
  description: |
    This template verifies if Amazon S3 buckets have server-side encryption enabled for protecting sensitive content at rest, using either AWS S3-managed keys (SSE-S3) or AWS KMS-managed keys (SSE-KMS).
  reference:
    - https://docs.aws.amazon.com/cli/latest/reference/s3api/get-bucket-encryption.html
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
        aws s3api get-bucket-encryption --bucket $bucket

    matchers:
      - type: word
        words:
          - "ServerSideEncryptionConfigurationNotFoundError"

    extractors:
      - type: dsl
        dsl:
          - '"The S3 bucket " + bucket +" is not encrypted at rest"'
# digest: 4b0a004830460221008d54485138a57d80518489a9e5691f926a8765f6f0dc9f30a52b2c49c9267029022100d1a778b27521d4b0d555051125edbafb190fb416d292d93afee189f7c6d25f1b:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_s3-server-side-encryption-server-side-encryption-on-amazon-s3-buckets.yaml`](../../pocs/2025/2025_s3-server-side-encryption-server-side-encryption-on-amazon-s3-buckets.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/s3/s3-server-side-encryption.yaml
- https://docs.aws.amazon.com/AmazonS3/latest/userguide/serv-side-encryption.html
- https://docs.aws.amazon.com/AmazonS3/latest/userguide/UsingServerSideEncryption.html
- https://docs.aws.amazon.com/AmazonS3/latest/userguide/bucket-encryption.html
- https://cloudstoragesecurity.com/news/what-you-need-to-know-about-amazon-s3-automatic-encryption
- https://crishantha.medium.com/aws-s3-server-side-encryption-608d01231ce1
- https://aws.amazon.com/about-aws/whats-new/2025/11/amazon-s3-bucket-level-standardize-encryption-types/
- https://www.bitslovers.com/server-side-encryption-on-amazon-s3-a-comprehensive-guide/
- https://www.learnaws.org/2022/10/09/aws-s3-server-side-encryption/
- https://repost.aws/questions/QUdzIgyxIkSCC00MtfabGsuA/s3-server-side-encryption-settings
- https://oneuptime.com/blog/post/2026-02-12-server-side-encryption-s3-managed-keys-sse-s3/view
