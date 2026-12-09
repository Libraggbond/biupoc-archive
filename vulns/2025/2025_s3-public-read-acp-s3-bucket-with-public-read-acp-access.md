---
title: 's3-public-read-acp: S3 Bucket with Public READ_ACP Access'
cve: ''
severity: 高危
type: ''
vendor: ''
product: s3
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/s3/s3-public-read-acp.yaml
biupoc_url: https://poc.biu.life/ti/rXqts-WC9o4M-tLDtIYQOv0VQzdvfv0ab0SB03WIdygm6gHWNZZHBH8TJmSksSKEMdG18WCDWo1oc9Qn89w_G_C-fTIoRZOwYodfhxwF
references:
- https://docs.aws.amazon.com/AmazonS3/latest/userguide/acl-overview.html
- https://orca.security/resources/blog/s3-bucket-allows-public-read-access/
- https://www.binadox.com/blog/binadox-article-s3-bucket-public-read-acp-access/
- https://www.intelligentdiscovery.io/controls/s3/aws-s3-public-read-acp
- https://docs.aws.amazon.com/config/latest/developerguide/s3-bucket-public-read-prohibited.html
- https://labs.detectify.com/writeups/a-deep-dive-into-aws-s3-access-controls-taking-full-control-over-your-assets/
- https://medium.com/@ssare/make-s3-bucket-public-with-object-read-only-via-terraform-0b71393b963e
---

# s3-public-read-acp: S3 Bucket with Public READ_ACP Access

> 数据来源：[BiuPoC](https://poc.biu.life/ti/rXqts-WC9o4M-tLDtIYQOv0VQzdvfv0ab0SB03WIdygm6gHWNZZHBH8TJmSksSKEMdG18WCDWo1oc9Qn89w_G_C-fTIoRZOwYodfhxwF) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：s3
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Verifies that Amazon S3 buckets do not permit public 'READ_ACP' (LIST) access to anonymous users, protecting against unauthorized data exposure

## PoC

```yaml
id: s3-public-read-acp

info:
  name: S3 Bucket with Public READ_ACP Access
  author: princechaddha
  severity: critical
  description: |
    Verifies that Amazon S3 buckets do not permit public 'READ_ACP' (LIST) access to anonymous users, protecting against unauthorized data exposure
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
          - '"Permission": "READ_ACP"'

    extractors:
      - type: dsl
        dsl:
          - '"The S3 bucket " + bucket +" have public READ_ACP access"'
# digest: 4a0a00473045022018893dcd711c223bd1710b044ac2ca975c026f4355112bd79f87dfe5b64d6974022100c180ed08579d6a9f946cc76bb08f9b7eba75d318a174178f44093b074c6b2da8:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_s3-public-read-acp-s3-bucket-with-public-read-acp-access.yaml`](../../pocs/2025/2025_s3-public-read-acp-s3-bucket-with-public-read-acp-access.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/s3/s3-public-read-acp.yaml
- https://docs.aws.amazon.com/AmazonS3/latest/userguide/acl-overview.html
- https://orca.security/resources/blog/s3-bucket-allows-public-read-access/
- https://www.binadox.com/blog/binadox-article-s3-bucket-public-read-acp-access/
- https://www.intelligentdiscovery.io/controls/s3/aws-s3-public-read-acp
- https://docs.aws.amazon.com/config/latest/developerguide/s3-bucket-public-read-prohibited.html
- https://labs.detectify.com/writeups/a-deep-dive-into-aws-s3-access-controls-taking-full-control-over-your-assets/
- https://medium.com/@ssare/make-s3-bucket-public-with-object-read-only-via-terraform-0b71393b963e
