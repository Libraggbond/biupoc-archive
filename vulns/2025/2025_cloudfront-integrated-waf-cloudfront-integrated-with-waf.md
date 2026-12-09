---
title: 'cloudfront-integrated-waf: CloudFront Integrated With WAF'
cve: ''
severity: 中危
type: ''
vendor: ''
product: CloudFront Integrated With WAF
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/cloudfront/cloudfront-integrated-waf.yaml
biupoc_url: https://poc.biu.life/ti/Zx16Y4x_q2UExbEByl6f62ZgGMgvdn4OwjGYJKE-gezxkvxBzve9Tjd3BCUD8rmuhke67jtAUKKO6VzaLXAWZJPq81yG
references:
- https://docs.aws.amazon.com/waf/latest/developerguide/cloudfront-features.html
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/CloudFront/cloudfront-integrated-with-waf.html
- https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/distribution-web-awswaf.html
- https://www.stormit.cloud/blog/aws-waf-cloudfront-integration/
- https://medium.com/@cauldric.cloud/securing-your-cloudfront-distributions-with-aws-waf-d29aadd92c19
- https://www.traceable.ai/blog-post/aws-waf-and-cloudfront-how-to-use-them-together
- https://github.com/aws-samples/accelerate-protect-website-using-cloudfront-and-aws-waf
- https://aws.amazon.com/about-aws/whats-new/2024/11/aws-application-load-balancer-cloudfront-integration-builtin-waf/
- https://waf-doc.inext.checkpoint.com/getting-started/deploy-enforcement-point/waf-as-a-service-waf-saas/integrating-waf-saas-with-aws-cloudfront
- https://docs.datadoghq.com/security/default_rules/7cf-b7e-cc9/
---

# cloudfront-integrated-waf: CloudFront Integrated With WAF

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Zx16Y4x_q2UExbEByl6f62ZgGMgvdn4OwjGYJKE-gezxkvxBzve9Tjd3BCUD8rmuhke67jtAUKKO6VzaLXAWZJPq81yG) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：CloudFront Integrated With WAF
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that all your Amazon CloudFront distributions are integrated with the Amazon Web Application Firewall (WAF) service to protect against application-layer attacks that can compromise the security of your websites/web applications or place unnecessary load on them

## PoC

```yaml
id: cloudfront-integrated-waf

info:
  name: CloudFront Integrated With WAF
  author: DhiyaneshDK
  severity: medium
  description: |
    Ensure that all your Amazon CloudFront distributions are integrated with the Amazon Web Application Firewall (WAF) service to protect against application-layer attacks that can compromise the security of your websites/web applications or place unnecessary load on them
  impact: |
    Lack of integration between CloudFront and a Web Application Firewall (WAF) increases vulnerability to web-based attacks, including DDoS, SQL injection, and cross-site scripting (XSS).
  remediation: |
    Integrate CloudFront with an appropriate Web Application Firewall (WAF) to filter and monitor HTTP requests, providing enhanced protection against common web threats.
  reference:
    - https://www.trendmicro.com/cloudoneconformity-staging/knowledge-base/aws/CloudFront/cloudfront-integrated-with-waf.html
    - http://docs.aws.amazon.com/waf/latest/developerguide/what-is-aws-waf.html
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
        aws cloudfront get-distribution --id $distribution --query 'Distribution.DistributionConfig.WebACLId' --region $region --output json

    matchers-condition: and
    matchers:
      - type: word
        words:
          - '""'

      - type: word
        words:
          - 'arn:'
        negative: true

    extractors:
      - type: dsl
        dsl:
          - '"CloudFront Integrated With WAF " + distribution + " is Disabled"'
# digest: 4a0a0047304502202d620642cc74990fe24716a6835537c17f0665b4f33110c47f495fa92f709ea1022100d5da002654b1eb9447b384320856fdac406517a81f3fea768bb8c0caacddd897:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_cloudfront-integrated-waf-cloudfront-integrated-with-waf.yaml`](../../pocs/2025/2025_cloudfront-integrated-waf-cloudfront-integrated-with-waf.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/cloudfront/cloudfront-integrated-waf.yaml
- https://docs.aws.amazon.com/waf/latest/developerguide/cloudfront-features.html
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/CloudFront/cloudfront-integrated-with-waf.html
- https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/distribution-web-awswaf.html
- https://www.stormit.cloud/blog/aws-waf-cloudfront-integration/
- https://medium.com/@cauldric.cloud/securing-your-cloudfront-distributions-with-aws-waf-d29aadd92c19
- https://www.traceable.ai/blog-post/aws-waf-and-cloudfront-how-to-use-them-together
- https://github.com/aws-samples/accelerate-protect-website-using-cloudfront-and-aws-waf
- https://aws.amazon.com/about-aws/whats-new/2024/11/aws-application-load-balancer-cloudfront-integration-builtin-waf/
- https://waf-doc.inext.checkpoint.com/getting-started/deploy-enforcement-point/waf-as-a-service-waf-saas/integrating-waf-saas-with-aws-cloudfront
- https://docs.datadoghq.com/security/default_rules/7cf-b7e-cc9/
