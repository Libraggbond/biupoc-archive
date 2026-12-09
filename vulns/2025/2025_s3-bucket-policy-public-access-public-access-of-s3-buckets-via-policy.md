---
title: 's3-bucket-policy-public-access: Public Access of S3 Buckets via Policy'
cve: ''
severity: 高危
type: ''
vendor: ''
product: s3 bucket policy
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/s3/s3-bucket-policy-public-access.yaml
biupoc_url: https://poc.biu.life/ti/d4senqtdnrFYIVrnfan8QnXBNIBWCICNSVjsqfeJPLdRfj1luHZEk-fAq4nJ_JHolC5hYMWKH8zaDBQcIpvLZYelrUeFOdN1q_qAXpz4ryE
references:
- https://docs.aws.amazon.com/AmazonS3/latest/userguide/example-bucket-policies.html
- https://medium.com/@chandrapal/bucket-policy-for-your-public-s3-bucket-7549c7e50acd
- https://securitylabs.datadoghq.com/cloud-security-atlas/vulnerabilities/s3-bucket-public-policy/
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/S3/s3-bucket-public-access-via-policy.html
- https://docs.aws.amazon.com/AmazonS3/latest/userguide/WebsiteAccessPermissionsReqd.html
- https://orca.security/resources/blog/s3-bucket-allows-public-access-via-bucket-policies/
- https://aws.amazon.com/blogs/storage/understanding-s3-block-public-access/
- https://stackoverflow.com/questions/2547046/make-a-bucket-public-in-amazon-s3
- https://repost.aws/knowledge-center/read-access-objects-s3-bucket
---

# s3-bucket-policy-public-access: Public Access of S3 Buckets via Policy

> 数据来源：[BiuPoC](https://poc.biu.life/ti/d4senqtdnrFYIVrnfan8QnXBNIBWCICNSVjsqfeJPLdRfj1luHZEk-fAq4nJ_JHolC5hYMWKH8zaDBQcIpvLZYelrUeFOdN1q_qAXpz4ryE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：s3 bucket policy
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

This template checks if Amazon S3 buckets are configured to prevent public access via bucket policies

## PoC

```yaml
id: s3-bucket-policy-public-access
info:
  name: Public Access of S3 Buckets via Policy
  author: princechaddha
  severity: critical
  description: |
    This template checks if Amazon S3 buckets are configured to prevent public access via bucket policies
  reference:
    - https://docs.aws.amazon.com/cli/latest/reference/s3api/get-bucket-policy.html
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
      - type: json
        internal: true
        name: buckets
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
      aws s3api get-bucket-policy --bucket $bucket --query Policy --output text

    matchers:
      - type: regex
        part: body
        regex:
          - '\{[^}]*?(?:(?:"Effect"\s*:\s*"Allow"[^}]*?"Principal"\s*:\s*(?:"\*"|\{\s*"AWS"\s*:\s*"\*"\s*\}))|(?:"Principal"\s*:\s*(?:"\*"|\{\s*"AWS"\s*:\s*"\*"\s*\})[^}]*?"Effect"\s*:\s*"Allow"))[^}]*?\}'

    extractors:
      - type: dsl
        dsl:
          - '"The S3 bucket " + bucket +" is publicly accessible via Policy"'
# digest: 4a0a0047304502204aa1c0bf7c39ed575786813f4442686d138c58747766d33101948713281ac9610221008b7dc698b16415a2e1262b4bf9da7afda5e909f72df76d03d403dab9b8f1d479:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_s3-bucket-policy-public-access-public-access-of-s3-buckets-via-policy.yaml`](../../pocs/2025/2025_s3-bucket-policy-public-access-public-access-of-s3-buckets-via-policy.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/s3/s3-bucket-policy-public-access.yaml
- https://docs.aws.amazon.com/AmazonS3/latest/userguide/example-bucket-policies.html
- https://medium.com/@chandrapal/bucket-policy-for-your-public-s3-bucket-7549c7e50acd
- https://securitylabs.datadoghq.com/cloud-security-atlas/vulnerabilities/s3-bucket-public-policy/
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/S3/s3-bucket-public-access-via-policy.html
- https://docs.aws.amazon.com/AmazonS3/latest/userguide/WebsiteAccessPermissionsReqd.html
- https://orca.security/resources/blog/s3-bucket-allows-public-access-via-bucket-policies/
- https://aws.amazon.com/blogs/storage/understanding-s3-block-public-access/
- https://stackoverflow.com/questions/2547046/make-a-bucket-public-in-amazon-s3
- https://repost.aws/knowledge-center/read-access-objects-s3-bucket
