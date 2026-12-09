---
title: 's3-public-read: S3 Bucket with Public READ Access'
cve: ''
severity: 高危
type: ''
vendor: ''
product: s3
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/s3/s3-public-read.yaml
biupoc_url: https://poc.biu.life/ti/wTy4u6yxPcAw6jPCt9GEkLyT5o5oWl9OS5Vgn3-PoghJR_XflZHQ5r9XUJvefAjwTJ0LwxwhESmV76CEgtCT2EB2TTAhwA
references:
- https://projectdiscovery.io/blog/aws-cloud-security-config-review-using-nuclei-templates
- https://repost.aws/knowledge-center/read-access-objects-s3-bucket
- https://stackoverflow.com/questions/58580042/how-to-set-public-read-only-access-on-amazon-s3-bucket
- https://docs.aws.amazon.com/config/latest/developerguide/s3-bucket-public-read-prohibited.html
- https://orca.security/resources/blog/s3-bucket-allows-public-read-access/
- https://docs.aws.amazon.com/AmazonS3/latest/userguide/WebsiteAccessPermissionsReqd.html
- https://medium.com/@chandrapal/bucket-policy-for-your-public-s3-bucket-7549c7e50acd
- https://repost.aws/knowledge-center/s3-public-read-access-acl
- https://www.reddit.com/r/aws/comments/14r9xs3/what_is_the_concern_with_granting_s3_bucket/
---

# s3-public-read: S3 Bucket with Public READ Access

> 数据来源：[BiuPoC](https://poc.biu.life/ti/wTy4u6yxPcAw6jPCt9GEkLyT5o5oWl9OS5Vgn3-PoghJR_XflZHQ5r9XUJvefAjwTJ0LwxwhESmV76CEgtCT2EB2TTAhwA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：s3
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Verifies that Amazon S3 buckets do not permit public 'READ' (LIST) access to anonymous users, protecting against unauthorized data exposure

## PoC

```yaml
id: s3-public-read

info:
  name: S3 Bucket with Public READ Access
  author: princechaddha
  severity: critical
  description: |
    Verifies that Amazon S3 buckets do not permit public 'READ' (LIST) access to anonymous users, protecting against unauthorized data exposure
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
          - '"Permission": "READ"'

    extractors:
      - type: dsl
        dsl:
          - '"The S3 bucket " + bucket +" have public READ access"'
# digest: 490a0046304402200714d057b96220457f882153c1fe101f98cac27af607c2dfd9dfc80d1135272002200c7be5cf0aed1629c3f0290a49039c5095f709f97a10971e7e34b9c8662b06ed:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_s3-public-read-s3-bucket-with-public-read-access.yaml`](../../pocs/2025/2025_s3-public-read-s3-bucket-with-public-read-access.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/s3/s3-public-read.yaml
- https://projectdiscovery.io/blog/aws-cloud-security-config-review-using-nuclei-templates
- https://repost.aws/knowledge-center/read-access-objects-s3-bucket
- https://stackoverflow.com/questions/58580042/how-to-set-public-read-only-access-on-amazon-s3-bucket
- https://docs.aws.amazon.com/config/latest/developerguide/s3-bucket-public-read-prohibited.html
- https://orca.security/resources/blog/s3-bucket-allows-public-read-access/
- https://docs.aws.amazon.com/AmazonS3/latest/userguide/WebsiteAccessPermissionsReqd.html
- https://medium.com/@chandrapal/bucket-policy-for-your-public-s3-bucket-7549c7e50acd
- https://repost.aws/knowledge-center/s3-public-read-access-acl
- https://www.reddit.com/r/aws/comments/14r9xs3/what_is_the_concern_with_granting_s3_bucket/
