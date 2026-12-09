---
title: 'cloudfront-insecure-protocol: CloudFront Insecure Origin SSL Protocols'
cve: ''
severity: 中危
type: ''
vendor: ''
product: CloudFront
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/cloudfront/cloudfront-insecure-protocol.yaml
biupoc_url: https://poc.biu.life/ti/_DxEk4Hy7YWyCksLgNinR6_CyMJmWOTwyYiMmn-1BeZWGDv5aLbdyB0DWryghp5dSxQSuNz8-isLAONuLsS2fj1SBd3PSFl87sK3I3Yy7g
references:
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/CloudFront/cloudfront-insecure-origin-ssl-protocols.html
- https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/secure-connections-supported-ciphers-cloudfront-to-origin.html
- https://cloud-kb.sentinelone.com/insecure-cloudfront-origin-protocol
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/aws-policies/aws-networking-policies/bc-aws-2-54
- https://www.stream.security/rules/ensure-that-cloudfront-distribution-is-not-using-insecure-ssl-protocols
- https://github.com/aquasecurity/cloud-security-remediation-guides/blob/master/en/aws/cloudfront/insecure-cloudfront-protocols.md
- https://www.clouddefense.ai/compliance-rules/aws-fs-practices/cloudfront/foundational-security-cloudfront-10
- https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/secure-connections-supported-viewer-protocols-ciphers.html
---

# cloudfront-insecure-protocol: CloudFront Insecure Origin SSL Protocols

> 数据来源：[BiuPoC](https://poc.biu.life/ti/_DxEk4Hy7YWyCksLgNinR6_CyMJmWOTwyYiMmn-1BeZWGDv5aLbdyB0DWryghp5dSxQSuNz8-isLAONuLsS2fj1SBd3PSFl87sK3I3Yy7g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：CloudFront
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that your Amazon CloudFront Content Delivery Network (CDN) distributions are not using insecure SSL protocols (i.e. SSLv3) for HTTPS communication between CloudFront edge locations and custom origins.

## PoC

```yaml
id: cloudfront-insecure-protocol

info:
  name: CloudFront Insecure Origin SSL Protocols
  author: DhiyaneshDK
  severity: medium
  description: |
    Ensure that your Amazon CloudFront Content Delivery Network (CDN) distributions are not using insecure SSL protocols (i.e. SSLv3) for HTTPS communication between CloudFront edge locations and custom origins.
  impact: |
    Insecure SSL protocols for CloudFront origins can expose sensitive data to interception and compromise, increasing the risk of man-in-the-middle attacks.
  remediation: |
    Configure your CloudFront distribution to enforce the use of secure SSL/TLS protocols (TLS 1.2 or higher) for all origins and disable support for outdated protocols like SSLv3 and TLS 1.0/1.1.
  reference:
    - https://www.trendmicro.com/cloudoneconformity-staging/knowledge-base/aws/CloudFront/cloudfront-insecure-origin-ssl-protocols.html
    - http://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/SecureConnections.html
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
        aws cloudfront get-distribution --id $distribution --query 'Distribution.DistributionConfig.Origins.Items[*].CustomOriginConfig.OriginSslProtocols.Items | []' --region $region --output json

    matchers:
      - type: word
        words:
          - "SSLv3"

    extractors:
      - type: dsl
        dsl:
          - '"CloudFront Uses SSLv3 Protocol in" + distribution'
# digest: 490a0046304402203f82a403b2d5299d4e40fe21ec8d29df8dca63b594e26c055fb1aea9e3b183e9022070d55cd893d231f70803f0755dfbf169c2917ea01d600a785c3b5e5e4277a9ae:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_cloudfront-insecure-protocol-cloudfront-insecure-origin-ssl-protocols.yaml`](../../pocs/2025/2025_cloudfront-insecure-protocol-cloudfront-insecure-origin-ssl-protocols.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/cloudfront/cloudfront-insecure-protocol.yaml
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/CloudFront/cloudfront-insecure-origin-ssl-protocols.html
- https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/secure-connections-supported-ciphers-cloudfront-to-origin.html
- https://cloud-kb.sentinelone.com/insecure-cloudfront-origin-protocol
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/aws-policies/aws-networking-policies/bc-aws-2-54
- https://www.stream.security/rules/ensure-that-cloudfront-distribution-is-not-using-insecure-ssl-protocols
- https://github.com/aquasecurity/cloud-security-remediation-guides/blob/master/en/aws/cloudfront/insecure-cloudfront-protocols.md
- https://www.clouddefense.ai/compliance-rules/aws-fs-practices/cloudfront/foundational-security-cloudfront-10
- https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/secure-connections-supported-viewer-protocols-ciphers.html
