---
title: 'cloudtrail-s3-bucket-logging: CloudTrail S3 Logging'
cve: ''
severity: 高危
type: ''
vendor: ''
product: CloudTrail
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/cloudtrail/cloudtrail-s3-bucket-logging.yaml
biupoc_url: https://poc.biu.life/ti/2LyNAy3ej-Cqk_M60bdO-JSDvykqrGUMK1U1EWAFIg6z75nIu-9JCPuElf6z7qz7aDrWjQUh57t_A7BI15SirVl6
references:
- https://docs.aws.amazon.com/AmazonS3/latest/userguide/cloudtrail-logging.html
- https://docs.aws.amazon.com/AmazonS3/latest/userguide/enable-cloudtrail-logging-for-s3.html
- https://medium.com/@gangulasairam4213/enable-cloudtrail-and-s3-access-logs-on-an-s3-bucket-6a709f394f52
- https://stackoverflow.com/questions/34136861/aws-s3-bucket-logs-vs-aws-cloudtrail
- https://blog.nashtechglobal.com/send-aws-cloudtrail-logs-to-the-s3-bucket/
- https://docs.aws.amazon.com/config/latest/developerguide/cloudtrail-s3-bucket-access-logging.html
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/CloudTrail/cloudtrail-s3-bucket-logging-enabled.html
---

# cloudtrail-s3-bucket-logging: CloudTrail S3 Logging

> 数据来源：[BiuPoC](https://poc.biu.life/ti/2LyNAy3ej-Cqk_M60bdO-JSDvykqrGUMK1U1EWAFIg6z75nIu-9JCPuElf6z7qz7aDrWjQUh57t_A7BI15SirVl6) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：CloudTrail
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure AWS CloudTrail logs are captured in S3 buckets with Server Access Logging enabled for audit and forensic purposes.

## PoC

```yaml
id: cloudtrail-s3-bucket-logging
info:
  name: CloudTrail S3 Logging
  author: princechaddha
  severity: high
  description: |
    Ensure AWS CloudTrail logs are captured in S3 buckets with Server Access Logging enabled for audit and forensic purposes.
  impact: |
    Without S3 Server Access Logging for CloudTrail, tracking unauthorized access or modifications to CloudTrail logs becomes difficult, impacting incident response and forensic analysis.
  remediation: |
    Enable Server Access Logging on the S3 bucket used by CloudTrail. Configure the logging feature to capture all requests made to the CloudTrail bucket.
  reference:
    - https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-log-file-validation-intro.html
  metadata:
    max-request: 3
  tags: cloud,devops,aws,amazon,s3,cloudtrail,aws-cloud-config
variables:
  region: "ap-south-1"

flow: |
  code(1)
  for(let CloudTrail of iterate(template.cloudtrailname)){
    set("trail", CloudTrail)
    code(2)
    for(let BucketNames of iterate(template.buckets)){
      set("bucket", BucketNames)
      code(3)
    }
  }

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: |
      aws cloudtrail list-trails --region $region --query 'Trails[*].Name' --output json

    extractors:
      - type: json
        name: cloudtrailname
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
      aws cloudtrail describe-trails --region $region --trail-name-list $trail --query 'trailList[*].S3BucketName'

    extractors:
      - type: json
        name: buckets
        internal: true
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
          - 'null'

    extractors:
      - type: dsl
        dsl:
          - '"Access logging is not enabled for the S3 bucket associated with CloudTrail trail " + trail'
# digest: 4a0a00473045022100b36f560e682fdf7547761f0196415f58dabdfb3c892e1e2ac862566266708ed4022008f2f86f1b84d5f2efb9ae26f448a535ff7e8c19e6647875caf873448987101d:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_cloudtrail-s3-bucket-logging-cloudtrail-s3-logging.yaml`](../../pocs/2025/2025_cloudtrail-s3-bucket-logging-cloudtrail-s3-logging.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/cloudtrail/cloudtrail-s3-bucket-logging.yaml
- https://docs.aws.amazon.com/AmazonS3/latest/userguide/cloudtrail-logging.html
- https://docs.aws.amazon.com/AmazonS3/latest/userguide/enable-cloudtrail-logging-for-s3.html
- https://medium.com/@gangulasairam4213/enable-cloudtrail-and-s3-access-logs-on-an-s3-bucket-6a709f394f52
- https://stackoverflow.com/questions/34136861/aws-s3-bucket-logs-vs-aws-cloudtrail
- https://blog.nashtechglobal.com/send-aws-cloudtrail-logs-to-the-s3-bucket/
- https://docs.aws.amazon.com/config/latest/developerguide/cloudtrail-s3-bucket-access-logging.html
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/CloudTrail/cloudtrail-s3-bucket-logging-enabled.html
