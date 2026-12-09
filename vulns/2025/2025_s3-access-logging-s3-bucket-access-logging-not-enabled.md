---
title: 's3-access-logging: S3 Bucket - Access Logging Not Enabled'
cve: ''
severity: 中危
type: ''
vendor: ''
product: S3
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/s3/s3-access-logging.yaml
biupoc_url: https://poc.biu.life/ti/TLroko2hSbosKSsKH1wxKxuC3p2GxcWUFuNO5FpRHSXTDONT2Zrq4j73g_fNjxQ0IHl4V7JvjxAEukp-d6-Z0UMKoW_HHEmpAQ
references:
- https://docs.aws.amazon.com/AmazonS3/latest/userguide/enable-server-access-logging.html
- https://docs.aws.amazon.com/AmazonS3/latest/userguide/troubleshooting-server-access-logging.html
- https://orca.security/resources/blog/s3-bucket-server-access-logging-is-disabled/
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/aws-policies/s3-policies/s3-13-enable-logging
- https://www.elastic.co/guide/en/security/8.19/aws-s3-bucket-server-access-logging-disabled.html
- https://github.com/aws/aws-cdk/issues/21874
- https://repost.aws/questions/QUyS_w-2mQQW2TNCmr_KiIfw/how-to-manage-aws-config-rule-securityhub-s3-bucket-logging-enabled-non-compliance-for-the-s3-logging-bucket-itself
- https://serverfault.com/questions/914384/s3-logs-do-not-appear-in-targeted-bucket
- https://www.reddit.com/r/aws/comments/1250tbx/want_to_enable_s3_logging_for_best_practice_but/
- https://stackoverflow.com/questions/78047132/want-to-enable-s3-access-logging-but-how-about-the-logs-for-the-logging-bucket
---

# s3-access-logging: S3 Bucket - Access Logging Not Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/TLroko2hSbosKSsKH1wxKxuC3p2GxcWUFuNO5FpRHSXTDONT2Zrq4j73g_fNjxQ0IHl4V7JvjxAEukp-d6-Z0UMKoW_HHEmpAQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：S3
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

This template verifies if the Server Access Logging feature is enabled for Amazon S3 buckets, which is essential for tracking access requests for security and audit purposes.

## PoC

```yaml
id: s3-access-logging
info:
  name: S3 Bucket - Access Logging Not Enabled
  author: princechaddha
  severity: medium
  description: |
    This template verifies if the Server Access Logging feature is enabled for Amazon S3 buckets, which is essential for tracking access requests for security and audit purposes.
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
        aws s3api get-bucket-logging --bucket $bucket --query 'LoggingEnabled'

    matchers:
      - type: word
        words:
          - "null"

    extractors:
      - type: dsl
        dsl:
          - '"The S3 bucket " + bucket +" does not have access logging enabled."'
# digest: 4a0a0047304502203c75e4fb81380c936939151cea8ad87f26593a71bd98ec550e4dd7a9dea8273b02210093c2c7969387aebf8e4559969f628fcec34ead50f7d705f5532b9db84382991f:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_s3-access-logging-s3-bucket-access-logging-not-enabled.yaml`](../../pocs/2025/2025_s3-access-logging-s3-bucket-access-logging-not-enabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/s3/s3-access-logging.yaml
- https://docs.aws.amazon.com/AmazonS3/latest/userguide/enable-server-access-logging.html
- https://docs.aws.amazon.com/AmazonS3/latest/userguide/troubleshooting-server-access-logging.html
- https://orca.security/resources/blog/s3-bucket-server-access-logging-is-disabled/
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/aws-policies/s3-policies/s3-13-enable-logging
- https://www.elastic.co/guide/en/security/8.19/aws-s3-bucket-server-access-logging-disabled.html
- https://github.com/aws/aws-cdk/issues/21874
- https://repost.aws/questions/QUyS_w-2mQQW2TNCmr_KiIfw/how-to-manage-aws-config-rule-securityhub-s3-bucket-logging-enabled-non-compliance-for-the-s3-logging-bucket-itself
- https://serverfault.com/questions/914384/s3-logs-do-not-appear-in-targeted-bucket
- https://www.reddit.com/r/aws/comments/1250tbx/want_to_enable_s3_logging_for_best_practice_but/
- https://stackoverflow.com/questions/78047132/want-to-enable-s3-access-logging-but-how-about-the-logs-for-the-logging-bucket
