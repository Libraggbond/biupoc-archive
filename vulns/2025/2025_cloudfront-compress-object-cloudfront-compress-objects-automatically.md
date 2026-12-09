---
title: 'cloudfront-compress-object: CloudFront Compress Objects Automatically'
cve: ''
severity: 低危
type: ''
vendor: ''
product: CloudFront
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/cloudfront/cloudfront-compress-object.yaml
biupoc_url: https://poc.biu.life/ti/r7LsfwO7Z2CKO0XZQNIoTBtBiMW4TJyLVJe4WlDqd8qxHQD43l5a8RKBasDTbN5-R1q8L4P2k6rh52hPGCbmWUU_wpjRiqTGxQI45TufYas
references:
- https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/ServingCompressedFiles.html
- https://www.binadox.com/blog/binadox-article-compress-objects-automatically/
- https://www.stream.security/rules/ensure-cloudfront-web-distributions-are-configured-to-compress-objects-files-automatically
- https://serverfault.com/questions/1052023/cloudfront-compress-objects-automatically-and-rest-api
- https://www.reddit.com/r/aws/comments/10lst3v/cloudfront_compress_objects_automatically_vs/
- https://cloudfix.com/blog/cloudfront-compression/
- https://repost.aws/knowledge-center/cloudfront-troubleshoot-compressed-files
- https://aws.amazon.com/blogs/aws/new-gzip-compression-support-for-amazon-cloudfront/
- https://dev.to/binhbv/configuring-cloudfront-to-compress-objects-in-aws-cdk-40n4
- https://cloudanix.com/docs/aws/audit/cloudfrontmonitoring/rules/cloudfront_compress_objects_automatically
---

# cloudfront-compress-object: CloudFront Compress Objects Automatically

> 数据来源：[BiuPoC](https://poc.biu.life/ti/r7LsfwO7Z2CKO0XZQNIoTBtBiMW4TJyLVJe4WlDqd8qxHQD43l5a8RKBasDTbN5-R1q8L4P2k6rh52hPGCbmWUU_wpjRiqTGxQI45TufYas) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：CloudFront
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that your Amazon CloudFront Content Delivery Network (CDN) distributions are configured to automatically compress content for web requests that include "Accept-Encoding: gzip" in the request header, in order to increase the websites/web applications performance and reduce bandwidth costs.

## PoC

```yaml
id: cloudfront-compress-object

info:
  name: CloudFront Compress Objects Automatically
  author: DhiyaneshDK
  severity: low
  description: |
    Ensure that your Amazon CloudFront Content Delivery Network (CDN) distributions are configured to automatically compress content for web requests that include "Accept-Encoding: gzip" in the request header, in order to increase the websites/web applications performance and reduce bandwidth costs.
  impact: |
    Disabling "Compress Objects Automatically" in CloudFront can lead to increased data transfer costs and slower page load times, negatively impacting user experience and performance.
  remediation: |
    Enable "Compress Objects Automatically" in CloudFront to reduce data transfer sizes, enhance loading speeds, and improve overall performance for end users.
  reference:
    - https://www.trendmicro.com/cloudoneconformity-staging/knowledge-base/aws/CloudFront/compress-objects-automatically.html
    - https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/ServingCompressedFiles.html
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
        aws cloudfront get-distribution-config --id $distribution --query 'DistributionConfig.CacheBehaviors.Items[*].Compress' --region $region --output text

    matchers:
      - type: word
        words:
          - "False"

    extractors:
      - type: dsl
        dsl:
          - '"CloudFront Compress Objects Automatically " + distribution + " is Disabled"'
# digest: 4a0a0047304502210094de0b064b70663a82dba4b63ac8d5b2663b8251696fd3bba81d0a375c0fcbe7022018997148c58889699314b47fb7586b8ca1d4092bc320438bfab6d104904fe6ac:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_cloudfront-compress-object-cloudfront-compress-objects-automatically.yaml`](../../pocs/2025/2025_cloudfront-compress-object-cloudfront-compress-objects-automatically.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/cloudfront/cloudfront-compress-object.yaml
- https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/ServingCompressedFiles.html
- https://www.binadox.com/blog/binadox-article-compress-objects-automatically/
- https://www.stream.security/rules/ensure-cloudfront-web-distributions-are-configured-to-compress-objects-files-automatically
- https://serverfault.com/questions/1052023/cloudfront-compress-objects-automatically-and-rest-api
- https://www.reddit.com/r/aws/comments/10lst3v/cloudfront_compress_objects_automatically_vs/
- https://cloudfix.com/blog/cloudfront-compression/
- https://repost.aws/knowledge-center/cloudfront-troubleshoot-compressed-files
- https://aws.amazon.com/blogs/aws/new-gzip-compression-support-for-amazon-cloudfront/
- https://dev.to/binhbv/configuring-cloudfront-to-compress-objects-in-aws-cdk-40n4
- https://cloudanix.com/docs/aws/audit/cloudfrontmonitoring/rules/cloudfront_compress_objects_automatically
