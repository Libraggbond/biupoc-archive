---
title: 'cloudfront-custom-certificates: Cloudfront Custom SSL/TLS Certificates - In Use'
cve: ''
severity: 中危
type: ''
vendor: ''
product: Cloudfront
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/cloudfront/cloudfront-custom-certificates.yaml
biupoc_url: https://poc.biu.life/ti/Nc87Hzt4WaGpLaDRRNmtlm7u9hs8b_k2oW1Zw1cZlp1uKl4tILIqT4582OQ4mLxPB5AbfZieEiZGP80NhrKOfPZdMchMgvoFvDpM4CUV7s6Ibluv
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.4
- https://docs.aws.amazon.com/config/latest/developerguide/cloudfront-custom-ssl-certificate.html
- https://repost.aws/knowledge-center/custom-ssl-certificate-cloudfront
- https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/cnames-and-https-requirements.html
- https://docs.datadoghq.com/security/default_rules/def-000-pfh/
- https://nuclei-templates.com/vulnerability/http/cves/2020/cve-2020-35234/
---

# cloudfront-custom-certificates: Cloudfront Custom SSL/TLS Certificates - In Use

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Nc87Hzt4WaGpLaDRRNmtlm7u9hs8b_k2oW1Zw1cZlp1uKl4tILIqT4582OQ4mLxPB5AbfZieEiZGP80NhrKOfPZdMchMgvoFvDpM4CUV7s6Ibluv) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Cloudfront
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that your Amazon CloudFront distributions are configured to use a custom SSL/TLS certificate instead of the default one.

## PoC

```yaml
id: cloudfront-custom-certificates

info:
  name: Cloudfront Custom SSL/TLS Certificates - In Use
  author: DhiyaneshDK
  severity: medium
  description: |
    Ensure that your Amazon CloudFront distributions are configured to use a custom SSL/TLS certificate instead of the default one.
  impact: |
    Failing to use custom SSL/TLS certificates in CloudFront can result in trust issues with end users, exposing your web content to man-in-the-middle attacks and potentially damaging your brand's reputation due to untrusted connection warnings.
  remediation: |
    Configure your Amazon CloudFront distribution to use custom SSL/TLS certificates to ensure secure and trusted connections for your users, enhancing data protection and maintaining brand integrity.
  reference:
    - https://www.trendmicro.com/cloudoneconformity-staging/knowledge-base/aws/CloudFront/cloudfront-distro-custom-tls.html
    - https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/CNAMEs.html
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
        aws cloudfront get-distribution --region $region --id $distribution --query 'Distribution.DistributionConfig.ViewerCertificate.CloudFrontDefaultCertificate' --output text

    matchers:
      - type: word
        words:
          - "False"

    extractors:
      - type: dsl
        dsl:
          - '"Cloudfront Custom SSL/TLS Certificates " + distribution + " In Use"'
# digest: 4b0a00483046022100f4348f4cb85e838f5be2e607133e43a5b3a4c72fdc94fd193eded1206bd6e1eb022100f883292e3ccc805f74f4d647813d0575945275eb447ae0f08901b9c3700fb162:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_cloudfront-custom-certificates-cloudfront-custom-ssl-tls-certificates-in-use.yaml`](../../pocs/2025/2025_cloudfront-custom-certificates-cloudfront-custom-ssl-tls-certificates-in-use.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/cloudfront/cloudfront-custom-certificates.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.4
- https://docs.aws.amazon.com/config/latest/developerguide/cloudfront-custom-ssl-certificate.html
- https://repost.aws/knowledge-center/custom-ssl-certificate-cloudfront
- https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/cnames-and-https-requirements.html
- https://docs.datadoghq.com/security/default_rules/def-000-pfh/
- https://nuclei-templates.com/vulnerability/http/cves/2020/cve-2020-35234/
