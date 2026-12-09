---
title: 'cloudfront-security-policy: CloudFront Security Policy'
cve: ''
severity: 中危
type: ''
vendor: ''
product: CloudFront
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/cloudfront/cloudfront-security-policy.yaml
biupoc_url: https://poc.biu.life/ti/tskXhupdSPFIvHB8vTVDJbjwaxMI7V-F1xHQMEiAiukMYK4FmqdZml7mN-0w0mpfv-XqyEZpPnKoSKO68e1-9qQ
references:
- https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/secure-connections-supported-viewer-protocols-ciphers.html
- https://repost.aws/knowledge-center/cloudfront-security-protocols-ciphers
- https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/security.html
- https://aws.amazon.com/about-aws/whats-new/2025/09/amazon-cloudfront-TLS-policy-post-quantum-support/
- https://docs.aws.amazon.com/config/latest/developerguide/cloudfront-security-policy-check.html
- https://cloudanix.com/docs/aws/audit/cloudfrontmonitoring/rules/cloudfront_security_policy
- https://aws.amazon.com/about-aws/whats-new/2021/06/amazon-cloudfront-announces-new-tlsv12_2021-security-policy-for-viewer-connections/
---

# cloudfront-security-policy: CloudFront Security Policy

> 数据来源：[BiuPoC](https://poc.biu.life/ti/tskXhupdSPFIvHB8vTVDJbjwaxMI7V-F1xHQMEiAiukMYK4FmqdZml7mN-0w0mpfv-XqyEZpPnKoSKO68e1-9qQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：CloudFront
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that your Amazon CloudFront distributions are using a security policy with minimum TLSv1.2 or TLSv1.3 and appropriate security ciphers for HTTPS viewer connections.

## PoC

```yaml
id: cloudfront-security-policy

info:
  name: CloudFront Security Policy
  author: DhiyaneshDK
  severity: medium
  description: |
    Ensure that your Amazon CloudFront distributions are using a security policy with minimum TLSv1.2 or TLSv1.3 and appropriate security ciphers for HTTPS viewer connections.
  impact: |
    Failing to use a security policy with a minimum of TLSv1.2 or TLSv1.3 and appropriate ciphers for HTTPS viewer connections in CloudFront can expose sensitive data to interception and reduce the overall security of your application.
  remediation: |
    Configure your Amazon CloudFront distributions to use a security policy that enforces a minimum of TLSv1.2 or TLSv1.3 and specifies secure ciphers for HTTPS viewer connections.
  reference:
    - https://www.trendmicro.com/cloudoneconformity-staging/knowledge-base/aws/CloudFront/security-policy.html
    - https://aws.amazon.com/about-aws/whats-new/2017/09/amazon-cloudfront-now-lets-you-select-a-security-policy-with-minimum-tls-v1_1-1_2-and-security-ciphers-for-viewer-connections/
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
        aws cloudfront get-distribution --id $distribution --query 'Distribution.DistributionConfig.ViewerCertificate.MinimumProtocolVersion' --region $region --output json

    matchers:
      - type: word
        words:
          - '"TLSv1"'
          - '"TLSv1_2016"'
          - '"TLSv1.1_2016"'
          - '"TLSv1.2_2018"'
          - '"TLSv1.2_2019"'

    extractors:
      - type: dsl
        dsl:
          - '"CloudFront Uses Insecure Protocols " + distribution'
# digest: 4b0a004830460221008c2f205519658e0b52736eb47e67a7a80b97db0fbf144406765b715caa5671070221008aa467383b6f43ebd7f7d4fa6c6f609ba95fafa2790aace7099570b6c5bcd980:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_cloudfront-security-policy-cloudfront-security-policy.yaml`](../../pocs/2025/2025_cloudfront-security-policy-cloudfront-security-policy.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/cloudfront/cloudfront-security-policy.yaml
- https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/secure-connections-supported-viewer-protocols-ciphers.html
- https://repost.aws/knowledge-center/cloudfront-security-protocols-ciphers
- https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/security.html
- https://aws.amazon.com/about-aws/whats-new/2025/09/amazon-cloudfront-TLS-policy-post-quantum-support/
- https://docs.aws.amazon.com/config/latest/developerguide/cloudfront-security-policy-check.html
- https://cloudanix.com/docs/aws/audit/cloudfrontmonitoring/rules/cloudfront_security_policy
- https://aws.amazon.com/about-aws/whats-new/2021/06/amazon-cloudfront-announces-new-tlsv12_2021-security-policy-for-viewer-connections/
