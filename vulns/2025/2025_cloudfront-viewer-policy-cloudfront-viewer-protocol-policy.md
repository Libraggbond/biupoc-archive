---
title: 'cloudfront-viewer-policy: CloudFront Viewer Protocol Policy'
cve: ''
severity: 中危
type: ''
vendor: ''
product: CloudFront Viewer Policy
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/cloudfront/cloudfront-viewer-policy.yaml
biupoc_url: https://poc.biu.life/ti/hmR8bD1-DJiPTMBVcGCVxcZNMqM1OItZxgubHRZ7WXPb2FVOfnfzFk4ecybCv7UQIhBTH0P_7mp5jlOYM7l--ko8a2kNupEI
references:
- https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/using-https-viewers-to-cloudfront.html
- https://docs.aws.amazon.com/config/latest/developerguide/cloudfront-viewer-policy-https.html
- https://repost.aws/knowledge-center/cloudfront-supported-protocols
- https://docs.datadoghq.com/security/code_security/iac_security/iac_rules/terraform/aws/cloudfront_viewer_protocol_policy_allows_http/
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/aws-policies/aws-networking-policies/networking-32
- https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/secure-connections-supported-viewer-protocols-ciphers.html
- https://www.binadox.com/blog/binadox-article-viewer-protocol-policy/
- https://aws.plainenglish.io/139-origin-protocol-policy-vs-viewer-protocol-policy-in-cloudfront-c7c49c30f1a6
- https://docs.aws.amazon.com/cdk/api/v2/python/aws_cdk.aws_cloudfront/ViewerProtocolPolicy.html
---

# cloudfront-viewer-policy: CloudFront Viewer Protocol Policy

> 数据来源：[BiuPoC](https://poc.biu.life/ti/hmR8bD1-DJiPTMBVcGCVxcZNMqM1OItZxgubHRZ7WXPb2FVOfnfzFk4ecybCv7UQIhBTH0P_7mp5jlOYM7l--ko8a2kNupEI) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：CloudFront Viewer Policy
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that the communication between your Amazon CloudFront distribution and its viewers is encrypted using HTTPS in order to secure the delivery of your web content.

## PoC

```yaml
id: cloudfront-viewer-policy

info:
  name: CloudFront Viewer Protocol Policy
  author: DhiyaneshDK
  severity: medium
  description: |
    Ensure that the communication between your Amazon CloudFront distribution and its viewers is encrypted using HTTPS in order to secure the delivery of your web content.
  impact: |
    Failing to enforce HTTPS for viewer connections in CloudFront can expose web content to interception and manipulation, compromising the security and integrity of sensitive data transmitted between users and the distribution
  remediation: |
    Configure your Amazon CloudFront distribution's viewer protocol policy to either redirect HTTP requests to HTTPS or require HTTPS connections exclusively, ensuring secure delivery of web content and protecting against potential data breaches.
  reference:
    - https://www.trendmicro.com/cloudoneconformity-staging/knowledge-base/aws/CloudFront/viewer-protocol-policy.html
    - https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/distribution-web-values-specify.html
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
        aws cloudfront get-distribution-config --id $distribution --query 'DistributionConfig.CacheBehaviors.Items[*].ViewerProtocolPolicy' --output json --region $region

    matchers:
      - type: word
        words:
          - '"allow-all"'

    extractors:
      - type: dsl
        dsl:
          - '"CloudFront Viewer Policy " + distribution + " allows all"'
# digest: 490a004630440220768d2a4c15a0516365ef4fe8d25f47e5c0f96c483617c859a77548cfe800ff5202204ab9615b2800dec6a7b7118656bad06d1f33ec1a43040081e0fc53d622215b36:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_cloudfront-viewer-policy-cloudfront-viewer-protocol-policy.yaml`](../../pocs/2025/2025_cloudfront-viewer-policy-cloudfront-viewer-protocol-policy.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/cloudfront/cloudfront-viewer-policy.yaml
- https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/using-https-viewers-to-cloudfront.html
- https://docs.aws.amazon.com/config/latest/developerguide/cloudfront-viewer-policy-https.html
- https://repost.aws/knowledge-center/cloudfront-supported-protocols
- https://docs.datadoghq.com/security/code_security/iac_security/iac_rules/terraform/aws/cloudfront_viewer_protocol_policy_allows_http/
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/aws-policies/aws-networking-policies/networking-32
- https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/secure-connections-supported-viewer-protocols-ciphers.html
- https://www.binadox.com/blog/binadox-article-viewer-protocol-policy/
- https://aws.plainenglish.io/139-origin-protocol-policy-vs-viewer-protocol-policy-in-cloudfront-c7c49c30f1a6
- https://docs.aws.amazon.com/cdk/api/v2/python/aws_cdk.aws_cloudfront/ViewerProtocolPolicy.html
