---
title: 's3-public-write-acp: S3 Bucket with Public WRITE_ACP Access'
cve: ''
severity: 高危
type: ''
vendor: ''
product: s3
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/s3/s3-public-write-acp.yaml
biupoc_url: https://poc.biu.life/ti/RMr-h43bmGnnwjPXyeQ-_nzlJ27ylt0t4wRESwanz25x1Ui3SAg6aq6weL0VYoapDHtA3hlgQbxKnV09x_eom_mQC9qipPkHlxrSxQKKvpE
references:
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/S3/s3-bucket-public-write-access.html
- https://docs.aws.amazon.com/AmazonS3/latest/userguide/acl-overview.html
- https://www.cloudanix.com/docs/aws/audit/s3publiccheck/rules/s3_allows_write_acp
- https://orca.security/resources/blog/s3-bucket-allows-public-read-access/
- https://docs.datadoghq.com/security/default_rules/5yq-fi1-8pn/
- https://repost.aws/knowledge-center/s3-public-access-acl
- https://www.binadox.com/blog/binadox-article-s3-bucket-authenticated-users-write-acp-access/
- https://labs.detectify.com/writeups/a-deep-dive-into-aws-s3-access-controls-taking-full-control-over-your-assets/
- https://www.clouddefense.ai/compliance-rules/nist-800-53-4/sc/s3-bucket-restrict-public-write-access
- https://auth0.com/blog/fantastic-public-s3-buckets-and-how-to-find-them/
---

# s3-public-write-acp: S3 Bucket with Public WRITE_ACP Access

> 数据来源：[BiuPoC](https://poc.biu.life/ti/RMr-h43bmGnnwjPXyeQ-_nzlJ27ylt0t4wRESwanz25x1Ui3SAg6aq6weL0VYoapDHtA3hlgQbxKnV09x_eom_mQC9qipPkHlxrSxQKKvpE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：s3
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checks if Amazon S3 buckets are secured against public WRITE_ACP access, preventing unauthorized modifications to access control permissions.

## PoC

```yaml
id: s3-public-write-acp
info:
  name: S3 Bucket with Public WRITE_ACP Access
  author: princechaddha
  severity: critical
  description: |
    Checks if Amazon S3 buckets are secured against public WRITE_ACP access, preventing unauthorized modifications to access control permissions.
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
          - '"Permission": "WRITE_ACP"'

    extractors:
      - type: dsl
        dsl:
          - '"The S3 bucket " + bucket +" have public WRITE_ACP access"'
# digest: 490a004630440220375eb24e307104f858dc824f8fa6252967178f9386b42fa600544f6e120c552c022061bc51077ad9e5ae712c7bebd797fc430322c97bf8d90a4ffba772d9e4067805:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_s3-public-write-acp-s3-bucket-with-public-write-acp-access.yaml`](../../pocs/2025/2025_s3-public-write-acp-s3-bucket-with-public-write-acp-access.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/s3/s3-public-write-acp.yaml
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/S3/s3-bucket-public-write-access.html
- https://docs.aws.amazon.com/AmazonS3/latest/userguide/acl-overview.html
- https://www.cloudanix.com/docs/aws/audit/s3publiccheck/rules/s3_allows_write_acp
- https://orca.security/resources/blog/s3-bucket-allows-public-read-access/
- https://docs.datadoghq.com/security/default_rules/5yq-fi1-8pn/
- https://repost.aws/knowledge-center/s3-public-access-acl
- https://www.binadox.com/blog/binadox-article-s3-bucket-authenticated-users-write-acp-access/
- https://labs.detectify.com/writeups/a-deep-dive-into-aws-s3-access-controls-taking-full-control-over-your-assets/
- https://www.clouddefense.ai/compliance-rules/nist-800-53-4/sc/s3-bucket-restrict-public-write-access
- https://auth0.com/blog/fantastic-public-s3-buckets-and-how-to-find-them/
