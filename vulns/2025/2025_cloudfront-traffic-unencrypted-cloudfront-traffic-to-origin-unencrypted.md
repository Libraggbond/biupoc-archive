---
title: 'cloudfront-traffic-unencrypted: CloudFront Traffic To Origin Unencrypted'
cve: ''
severity: 中危
type: ''
vendor: ''
product: CloudFront
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/cloudfront/cloudfront-traffic-unencrypted.yaml
biupoc_url: https://poc.biu.life/ti/PdqvRIlSa5lZoxsTIURzQRkl3USSHdEgbhOg93TsjC8N0N4RnQmFcF6DMU93hhij9u8ItzDJPf_rNlT-Ft8GifVR8I7d0M5v1V_6Fzo_Pw
references:
- https://docs.aws.amazon.com/config/latest/developerguide/cloudfront-traffic-to-origin-encrypted.html
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/CloudFront/cloudfront-traffic-to-origin-unencrypted.html
- https://github.com/hashicorp/policy-library-nist-policy-set-for-aws-terraform/blob/main/docs/policies/cloudfront-distributions-should-encrypt-traffic-to-custom-origins.md
- https://docs.datadoghq.com/security/default_rules/def-000-rno/
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/aws-policies/aws-networking-policies/bc-aws-2-72
- https://asecure.cloud/a/cfgrule_cloudfront-traffic-to-origin-encrypted/
- https://aquasecurity.github.io/tfsec/v1.0.0-rc.8/checks/aws/cloudfront/enforce-https/
- https://www.reddit.com/r/aws/comments/d6i8ks/benefit_of_having_only_https_between_cloudfront/
- https://support.icompaas.com/support/solutions/articles/62000233514-ensure-cloudfront-distributions-encrypt-traffic-to-custom-origins
- https://guides.spectralops.io/docs/d9_aws_cry_79
---

# cloudfront-traffic-unencrypted: CloudFront Traffic To Origin Unencrypted

> 数据来源：[BiuPoC](https://poc.biu.life/ti/PdqvRIlSa5lZoxsTIURzQRkl3USSHdEgbhOg93TsjC8N0N4RnQmFcF6DMU93hhij9u8ItzDJPf_rNlT-Ft8GifVR8I7d0M5v1V_6Fzo_Pw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：CloudFront
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that the communication between your Amazon CloudFront distributions and their custom origins is encrypted using HTTPS in order to secure the delivery of your web content and fulfill compliance requirements for encryption in transit.

## PoC

```yaml
id: cloudfront-traffic-unencrypted

info:
  name: CloudFront Traffic To Origin Unencrypted
  author: DhiyaneshDK
  severity: medium
  description: |
    Ensure that the communication between your Amazon CloudFront distributions and their custom origins is encrypted using HTTPS in order to secure the delivery of your web content and fulfill compliance requirements for encryption in transit.
  impact: |
    Unencrypted traffic between CloudFront and custom origins can expose sensitive data during transmission, leading to potential data breaches and non-compliance with encryption standards.
  remediation: |
    Ensure that all communications between your Amazon CloudFront distributions and custom origins are encrypted by configuring them to use HTTPS, thereby securing the delivery of web content and meeting compliance requirements for encryption in transit.
  reference:
    - https://www.trendmicro.com/cloudoneconformity-staging/knowledge-base/aws/CloudFront/cloudfront-traffic-to-origin-unencrypted.html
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
        aws cloudfront get-distribution --id $distribution --query 'Distribution.DistributionConfig.Origins.Items[*].CustomOriginConfig.OriginProtocolPolicy' --region $region --output json

    matchers:
      - type: word
        words:
          - '"http-only"'

    extractors:
      - type: dsl
        dsl:
          - '"CloudFront " + distribution + " uses HTTP Only"'
# digest: 4a0a00473045022100bfff3b1784cc0acf0fef51f467228b62784fcb9d9b3cd974296304ecbc5c95c70220728e3fd804a5f14282e58482febe903e75391471a5f25b9534ca99676f8965fc:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_cloudfront-traffic-unencrypted-cloudfront-traffic-to-origin-unencrypted.yaml`](../../pocs/2025/2025_cloudfront-traffic-unencrypted-cloudfront-traffic-to-origin-unencrypted.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/cloudfront/cloudfront-traffic-unencrypted.yaml
- https://docs.aws.amazon.com/config/latest/developerguide/cloudfront-traffic-to-origin-encrypted.html
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/CloudFront/cloudfront-traffic-to-origin-unencrypted.html
- https://github.com/hashicorp/policy-library-nist-policy-set-for-aws-terraform/blob/main/docs/policies/cloudfront-distributions-should-encrypt-traffic-to-custom-origins.md
- https://docs.datadoghq.com/security/default_rules/def-000-rno/
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/aws-policies/aws-networking-policies/bc-aws-2-72
- https://asecure.cloud/a/cfgrule_cloudfront-traffic-to-origin-encrypted/
- https://aquasecurity.github.io/tfsec/v1.0.0-rc.8/checks/aws/cloudfront/enforce-https/
- https://www.reddit.com/r/aws/comments/d6i8ks/benefit_of_having_only_https_between_cloudfront/
- https://support.icompaas.com/support/solutions/articles/62000233514-ensure-cloudfront-distributions-encrypt-traffic-to-custom-origins
- https://guides.spectralops.io/docs/d9_aws_cry_79
