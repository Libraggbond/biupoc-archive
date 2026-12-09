---
title: 's3-public-write: S3 Bucket with Public WRITE Access'
cve: ''
severity: 高危
type: ''
vendor: ''
product: s3
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/s3/s3-public-write.yaml
biupoc_url: https://poc.biu.life/ti/852XtHRMWWxcVpa5AJrp_iaQyk5UGNrBQAZwYKdZhgNJvGb2vLmsSUufByyB1zPieheR2BUsuQ4bvLlsGuAOGRzb6_liXvig
references:
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/S3/s3-bucket-public-write-access.html
- https://docs.aws.amazon.com/config/latest/developerguide/s3-bucket-public-write-prohibited.html
- https://stackoverflow.com/questions/41638167/s3-policy-public-write-but-only-authenticated-read
- https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_s3_rw-bucket.html
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/aws-policies/s3-policies/s3-2-acl-write-permissions-everyone
- https://www.intelligentdiscovery.io/controls/s3/aws-s3-public-write-access
- https://marcqualie.com/blog/post/write-only-s3-permissions
- https://auth0.com/blog/fantastic-public-s3-buckets-and-how-to-find-them/
---

# s3-public-write: S3 Bucket with Public WRITE Access

> 数据来源：[BiuPoC](https://poc.biu.life/ti/852XtHRMWWxcVpa5AJrp_iaQyk5UGNrBQAZwYKdZhgNJvGb2vLmsSUufByyB1zPieheR2BUsuQ4bvLlsGuAOGRzb6_liXvig) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：s3
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checks if Amazon S3 buckets are secured against public WRITE access, preventing unauthorized modifications to access control permissions.

## PoC

```yaml
id: s3-public-write
info:
  name: S3 Bucket with Public WRITE Access
  author: princechaddha
  severity: critical
  description: |
    Checks if Amazon S3 buckets are secured against public WRITE access, preventing unauthorized modifications to access control permissions.
  reference:
    - https://docs.aws.amazon.com/cli/latest/reference/s3api/get-bucket-acl.html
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
        aws s3api get-bucket-acl --bucket $bucket --query 'Grants[?(Grantee.URI==`http://acs.amazonaws.com/groups/global/AllUsers`)]'

    matchers:
      - type: word
        words:
          - '"Permission": "WRITE"'

    extractors:
      - type: dsl
        dsl:
          - '"The S3 bucket " + bucket +" have public WRITE access"'
# digest: 4b0a00483046022100d99877590e07d7434dce5334e556640c79137c44c1364159f577d1cb4e7ea6c60221009aaa5f2b574545b10e528d89cc49c9d1c7b6ebbfe35467b3d948ec9a7a36b935:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_s3-public-write-s3-bucket-with-public-write-access.yaml`](../../pocs/2025/2025_s3-public-write-s3-bucket-with-public-write-access.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/s3/s3-public-write.yaml
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/S3/s3-bucket-public-write-access.html
- https://docs.aws.amazon.com/config/latest/developerguide/s3-bucket-public-write-prohibited.html
- https://stackoverflow.com/questions/41638167/s3-policy-public-write-but-only-authenticated-read
- https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_s3_rw-bucket.html
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/aws-policies/s3-policies/s3-2-acl-write-permissions-everyone
- https://www.intelligentdiscovery.io/controls/s3/aws-s3-public-write-access
- https://marcqualie.com/blog/post/write-only-s3-permissions
- https://auth0.com/blog/fantastic-public-s3-buckets-and-how-to-find-them/
