---
title: 's3-auth-fullcontrol: Restrict S3 Buckets FULL_CONTROL Access for Authenticated Users'
cve: ''
severity: 高危
type: ''
vendor: ''
product: s3
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/s3/s3-auth-fullcontrol.yaml
biupoc_url: https://poc.biu.life/ti/Kmdp-_6vXQ4cFRqAssEw5Vu7zS4mtQk8JWnNCv8ils5J4Tsm1voV8a68D6ZZhth9PnoW_led2cf0DXg085yu9KkOKVDeIQ3xFInY9QWAVmtZ1o3bkqN9j9Df-Ois1wJKXIlB1QE4Xtk
references:
- https://www.binadox.com/blog/binadox-article-s3-bucket-authenticated-users-full-control-access/
- https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-management.html
- https://docs.aws.amazon.com/AmazonS3/latest/userguide/acl-overview.html
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/S3/s3-bucket-public-full-control-access.html
- https://guides.spectralops.io/docs/d9_aws_iam_100
- https://repost.aws/knowledge-center/secure-s3-resources
- https://mygit.osfipin.com/release/152181209
- https://www.intelligentdiscovery.io/controls/s3/aws-s3-authenticated-full-control
- https://labs.detectify.com/writeups/a-deep-dive-into-aws-s3-access-controls-taking-full-control-over-your-assets/
- https://medium.com/geekculture/s3-authorization-refresher-ff3ba6cdc931
---

# s3-auth-fullcontrol: Restrict S3 Buckets FULL_CONTROL Access for Authenticated Users

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Kmdp-_6vXQ4cFRqAssEw5Vu7zS4mtQk8JWnNCv8ils5J4Tsm1voV8a68D6ZZhth9PnoW_led2cf0DXg085yu9KkOKVDeIQ3xFInY9QWAVmtZ1o3bkqN9j9Df-Ois1wJKXIlB1QE4Xtk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：s3
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checks if Amazon S3 buckets grant FULL_CONTROL access to authenticated users, preventing unauthorized operations

## PoC

```yaml
id: s3-auth-fullcontrol
info:
  name: Restrict S3 Buckets FULL_CONTROL Access for Authenticated Users
  author: princechaddha
  severity: critical
  description: |
    Checks if Amazon S3 buckets grant FULL_CONTROL access to authenticated users, preventing unauthorized operations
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
        aws s3api get-bucket-acl --bucket $bucket --query 'Grants[?(Grantee.URI==`http://acs.amazonaws.com/groups/global/AuthenticatedUsers`)]'

    matchers:
      - type: word
        words:
          - '"Permission": "FULL_CONTROL"'

    extractors:
      - type: dsl
        dsl:
          - '"FULL_CONTROL is enabled for Authenticated Users on S3 Bucket " + bucket'
# digest: 490a0046304402201b8296a6828ae2b35d3454c1f92ef6d96b2a09cb4b22967494d3313f39d114030220579ce49b530440be34e8d11749678af4fbea901d9f0471403cee2bb284368d72:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_s3-auth-fullcontrol-restrict-s3-buckets-full-control-access-for-authenticated-users.yaml`](../../pocs/2025/2025_s3-auth-fullcontrol-restrict-s3-buckets-full-control-access-for-authenticated-users.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/s3/s3-auth-fullcontrol.yaml
- https://www.binadox.com/blog/binadox-article-s3-bucket-authenticated-users-full-control-access/
- https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-management.html
- https://docs.aws.amazon.com/AmazonS3/latest/userguide/acl-overview.html
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/S3/s3-bucket-public-full-control-access.html
- https://guides.spectralops.io/docs/d9_aws_iam_100
- https://repost.aws/knowledge-center/secure-s3-resources
- https://mygit.osfipin.com/release/152181209
- https://www.intelligentdiscovery.io/controls/s3/aws-s3-authenticated-full-control
- https://labs.detectify.com/writeups/a-deep-dive-into-aws-s3-access-controls-taking-full-control-over-your-assets/
- https://medium.com/geekculture/s3-authorization-refresher-ff3ba6cdc931
