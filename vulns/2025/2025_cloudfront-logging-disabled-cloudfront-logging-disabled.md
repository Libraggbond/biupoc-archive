---
title: 'cloudfront-logging-disabled: Cloudfront Logging Disabled'
cve: ''
severity: 中危
type: ''
vendor: ''
product: Cloudfront
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/cloudfront/cloudfront-logging-disabled.yaml
biupoc_url: https://poc.biu.life/ti/r2kClBolbjdmnAAYyP9m8b9vUyoBDgx3CYp1El2yiz5l6LuvwqE8yIhzjeImj0_fc1uCoPPtWJJYqq7Aj_3J
references:
- https://orca.security/resources/blog/cloudfront-distributions-logging-is-disabled/
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/aws-policies/aws-logging-policies/logging-20
- https://cloud-kb.sentinelone.com/migration/cloudfront-logging-disabled
- http://docs.kics.io/2.1.1/queries/ansible-queries/aws/d31cb911-bf5b-4eb6-9fc3-16780c77c7bd/
- https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/standard-logging.html
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/CloudFront/cloudfront-logging-enabled.html
- https://docs.datadoghq.com/security/default_rules/715-d44-428/
- https://repost.aws/questions/QUKC3ktiuRRnSYJbU6RzGHJQ/cloudfront-standard-logging-is-disabled-and-only-option-i-see-is-to-upgrade-to-pro
- https://docs.kics.io/2.1.9/queries/terraform-queries/aws/94690d79-b3b0-43de-b656-84ebef5753e5/
- https://hub.prowler.com/check/cloudfront_distributions_logging_enabled
---

# cloudfront-logging-disabled: Cloudfront Logging Disabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/r2kClBolbjdmnAAYyP9m8b9vUyoBDgx3CYp1El2yiz5l6LuvwqE8yIhzjeImj0_fc1uCoPPtWJJYqq7Aj_3J) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Cloudfront
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that access (standard) logging is enabled for your Amazon CloudFront distributions in order to track all viewer requests for the web content delivered through the Content Delivery Network (CDN).

## PoC

```yaml
id: cloudfront-logging-disabled

info:
  name: Cloudfront Logging Disabled
  author: DhiyaneshDK
  severity: medium
  description: |
    Ensure that access (standard) logging is enabled for your Amazon CloudFront distributions in order to track all viewer requests for the web content delivered through the Content Delivery Network (CDN).
  impact: |
    Disabling CloudFront logging reduces visibility into traffic patterns, hinders incident response and forensic analysis, compromises compliance efforts, and limits troubleshooting capabilities, increasing security risks.
  remediation: |
    Enable encryption for all existing EBS volumes and ensure that all new volumes created are configured to use encryption by default. Additionally, update any snapshots to be encrypted and use AWS Key Management Service (KMS) to manage encryption keys securely.
  reference:
    - https://www.trendmicro.com/cloudoneconformity-staging/knowledge-base/aws/CloudFront/cloudfront-logging-enabled.html
    - http://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/AccessLogs.html
  tags: cloud,devops,aws,amazon,cloudfront,aws-cloud-config

variables:
  region: "us-west-2"

flow: |
  code(1)
  for(let DistributionListItemsId of iterate(template.distributions)){
    set("distribution", DistributionListItemsId)
    code(2)
  }

self-contained: true

code:
  - engine:
      - sh
      - bash

    source: |
      aws cloudfront list-distributions --output table --query 'DistributionList.Items[*].Id' --region $region --output json

    extractors:
      - type: json
        name: distributions
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash

    source: |
        aws cloudfront get-distribution --id $distribution --query 'Distribution.DistributionConfig.Logging.Enabled' --region $region --output text

    matchers:
      - type: word
        words:
          - "False"

    extractors:
      - type: dsl
        dsl:
          - '"Cloudfront Logging " + distribution + " is Disabled"'
# digest: 4a0a0047304502200285c729ba0b638126b679fa50d620ddaa0c8ccf98e7fb0d5292f8f7f544746c022100e46eb51abb3cb736a33c0648ff14957f1285349c4e4f5bc69dc2ad222e1dc07b:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_cloudfront-logging-disabled-cloudfront-logging-disabled.yaml`](../../pocs/2025/2025_cloudfront-logging-disabled-cloudfront-logging-disabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/cloudfront/cloudfront-logging-disabled.yaml
- https://orca.security/resources/blog/cloudfront-distributions-logging-is-disabled/
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/aws-policies/aws-logging-policies/logging-20
- https://cloud-kb.sentinelone.com/migration/cloudfront-logging-disabled
- http://docs.kics.io/2.1.1/queries/ansible-queries/aws/d31cb911-bf5b-4eb6-9fc3-16780c77c7bd/
- https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/standard-logging.html
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/CloudFront/cloudfront-logging-enabled.html
- https://docs.datadoghq.com/security/default_rules/715-d44-428/
- https://repost.aws/questions/QUKC3ktiuRRnSYJbU6RzGHJQ/cloudfront-standard-logging-is-disabled-and-only-option-i-see-is-to-upgrade-to-pro
- https://docs.kics.io/2.1.9/queries/terraform-queries/aws/94690d79-b3b0-43de-b656-84ebef5753e5/
- https://hub.prowler.com/check/cloudfront_distributions_logging_enabled
