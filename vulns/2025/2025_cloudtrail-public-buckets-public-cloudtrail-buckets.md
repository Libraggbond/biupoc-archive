---
title: 'cloudtrail-public-buckets: Public CloudTrail Buckets'
cve: ''
severity: 高危
type: ''
vendor: ''
product: cloudtrail-public-buckets
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/cloudtrail/cloudtrail-public-buckets.yaml
biupoc_url: https://poc.biu.life/ti/XmLQ6t5avhivx308MS2XlItBCZrS9-qD500aANmo4jQgfYTVDZ3okkSmIcEYE61UH3VvXPBar_KnaKVI9sBWNg
references:
- https://mygit.osfipin.com/release/152181209
- https://docs.aws.amazon.com/config/latest/developerguide/cloudtrail-s3-bucket-public-access-prohibited.html
- https://auth0.com/blog/fantastic-public-s3-buckets-and-how-to-find-them/
- https://orca.security/resources/blog/s3-bucket-used-to-store-cloudtrail-logs-is-publicly-accessible/
- https://www.stream.security/rules/ensure-the-s3-bucket-for-cloudtrail-logs-is-not-publicly-accessible
- https://docs.aws.amazon.com/awscloudtrail/latest/userguide/best-practices-security.html
- https://www.binadox.com/blog/binadox-article-cloudtrail-bucket-publicly-accessible/
- https://orca.security/resources/blog/cloudtrail-bucket-is-publicly-accessible/
- https://www.intelligentdiscovery.io/controls/cloudtrail/cloudtrail-bucket-private
- https://docs.aws.amazon.com/awscloudtrail/latest/userguide/create-s3-bucket-policy-for-cloudtrail.html
- https://aws.amazon.com/blogs/storage/find-public-s3-buckets-in-your-aws-account/
- https://summitroute.com/blog/2020/10/09/public_dataset_of_cloudtrail_logs_from_flaws_cloud/
---

# cloudtrail-public-buckets: Public CloudTrail Buckets

> 数据来源：[BiuPoC](https://poc.biu.life/ti/XmLQ6t5avhivx308MS2XlItBCZrS9-qD500aANmo4jQgfYTVDZ3okkSmIcEYE61UH3VvXPBar_KnaKVI9sBWNg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：cloudtrail-public-buckets
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Identifies AWS CloudTrail S3 buckets that are publicly accessible, risking exposure of sensitive log data.

## PoC

```yaml
id: cloudtrail-public-buckets
info:
  name: Public CloudTrail Buckets
  author: princechaddha
  severity: critical
  description: |
    Identifies AWS CloudTrail S3 buckets that are publicly accessible, risking exposure of sensitive log data.
  impact: |
    Unauthorized access to CloudTrail logs can lead to data leakage, compromising the integrity and confidentiality of cloud operations.
  remediation: |
    Restrict S3 bucket access using bucket policies or IAM policies to ensure that CloudTrail logs are not publicly accessible.
  reference:
    - https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-find-log-files.html
  metadata:
    max-request: 2
  tags: cloud,devops,aws,amazon,s3,aws-cloud-config
variables:
  region: "ap-south-1"

flow: |
  code(1)
  for(let CloudTrail of iterate(template.cloudtrailname)){
    set("trail", CloudTrail)
    code(2)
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
         aws cloudtrail describe-trails --region $region --trail-name-list $trail --query 'trailList[*].IncludeGlobalServiceEvents'

    matchers:
      - type: word
        words:
          - "false"

    extractors:
      - type: dsl
        dsl:
          - '"CloudTrail trail" + trail + " is not configured to record API calls for AWS global services"'
# digest: 4a0a004730450221009199fc98dbbde4ee65e05efcf675a415ed8ec5b2e67e9804cb4a039f9cb6a59a02201ae662ec7da6b032d1dd62ba6ea0022da7bcec42c846387e7a62e53cc2cee466:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_cloudtrail-public-buckets-public-cloudtrail-buckets.yaml`](../../pocs/2025/2025_cloudtrail-public-buckets-public-cloudtrail-buckets.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/cloudtrail/cloudtrail-public-buckets.yaml
- https://mygit.osfipin.com/release/152181209
- https://docs.aws.amazon.com/config/latest/developerguide/cloudtrail-s3-bucket-public-access-prohibited.html
- https://auth0.com/blog/fantastic-public-s3-buckets-and-how-to-find-them/
- https://orca.security/resources/blog/s3-bucket-used-to-store-cloudtrail-logs-is-publicly-accessible/
- https://www.stream.security/rules/ensure-the-s3-bucket-for-cloudtrail-logs-is-not-publicly-accessible
- https://docs.aws.amazon.com/awscloudtrail/latest/userguide/best-practices-security.html
- https://www.binadox.com/blog/binadox-article-cloudtrail-bucket-publicly-accessible/
- https://orca.security/resources/blog/cloudtrail-bucket-is-publicly-accessible/
- https://www.intelligentdiscovery.io/controls/cloudtrail/cloudtrail-bucket-private
- https://docs.aws.amazon.com/awscloudtrail/latest/userguide/create-s3-bucket-policy-for-cloudtrail.html
- https://aws.amazon.com/blogs/storage/find-public-s3-buckets-in-your-aws-account/
- https://summitroute.com/blog/2020/10/09/public_dataset_of_cloudtrail_logs_from_flaws_cloud/
