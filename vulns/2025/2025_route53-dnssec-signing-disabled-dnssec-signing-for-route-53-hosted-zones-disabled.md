---
title: 'route53-dnssec-signing-disabled: DNSSEC Signing for Route 53 Hosted Zones - Disabled'
cve: ''
severity: 中危
type: ''
vendor: ''
product: route53
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/route53/route53-dnssec-signing-disabled.yaml
biupoc_url: https://poc.biu.life/ti/7JaUb8gLW3a7lCwMBmVyiM84X1brwl9hNCUuFIX2Fgxz_uintOZdRxy-B1g4lCJByWorO2fXBmmjif784Lij-8ZSpxMkx3_v-VM9OZYugyLGDiXm0yKcmqBNGZbMMnFjUA
references:
- https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/dns-configuring-dnssec-disable.html
- https://repost.aws/questions/QUBqdF42Y5RKOwoFG9168qmQ/forcefully-disable-dnssec-for-route53-domain
- https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/dns-configuring-dnssec.html
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/Route53/enable-dnssec-signing.html
- https://oneuptime.com/blog/post/2026-01-15-dnssec-aws-route53/view
- https://www.pulumi.com/registry/packages/aws/api-docs/route53/hostedzonednssec/
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/aws-policies/aws-networking-policies/bc-aws-2-38
- https://www.binadox.com/blog/binadox-article-enable-dnssec-signing/
- https://stackoverflow.com/questions/78292231/disabling-dnssec-route53
- https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/dns-configuring-dnssec-troubleshoot.html
---

# route53-dnssec-signing-disabled: DNSSEC Signing for Route 53 Hosted Zones - Disabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/7JaUb8gLW3a7lCwMBmVyiM84X1brwl9hNCUuFIX2Fgxz_uintOZdRxy-B1g4lCJByWorO2fXBmmjif784Lij-8ZSpxMkx3_v-VM9OZYugyLGDiXm0yKcmqBNGZbMMnFjUA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：route53
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that Domain Name System Security Extensions (DNSSEC) signing is enabled for your Amazon Route 53 public hosted zones in order to protect your domains against spoofing and cache poisoning attacks. By default, DNSSEC signing is not enabled for Route 53 hosted zones.

## PoC

```yaml
id: route53-dnssec-signing-disabled

info:
  name: DNSSEC Signing for Route 53 Hosted Zones - Disabled
  author: DhiyaneshDK
  severity: medium
  description: |
    Ensure that Domain Name System Security Extensions (DNSSEC) signing is enabled for your Amazon Route 53 public hosted zones in order to protect your domains against spoofing and cache poisoning attacks. By default, DNSSEC signing is not enabled for Route 53 hosted zones.
  impact: |
    Attackers can hijack the process of domain/IP lookup and redirect users to malicious web content through DNS hijacking and Man-In-The-Middle (MITM) attacks. DNSSEC security feature helps mitigate the risk of such attacks by encrypting signing DNS records.
  remediation: |
    Enable DNSSEC signing in the Route 53 console for the hosted zone, sign the zone with a strong key algorithm, and ensure all DNS records are published correctly.
  reference:
    - https://www.trendmicro.com/cloudoneconformity-staging/knowledge-base/aws/Route53/enable-query-logging.html
    - https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/monitoring-overview.html
  tags: cloud,devops,aws,amazon,route53,aws-cloud-config

variables:
  region: "us-west-2"

flow: |
  code(1)
  for(let HostedZones of iterate(template.hostedzones)){
    set("hostedzone", HostedZones)
    code(2)
  }

self-contained: true

code:
  - engine:
      - sh
      - bash
    source: |
      aws route53 list-hosted-zones --region $region --query "HostedZones[*].Id" --output json

    extractors:
      - type: json
        name: hostedzones
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash

    source: |
        aws route53 get-dnssec --region $region --hosted-zone-id "$hostedzone" --query "Status.ServeSignature" --output json

    matchers:
      - type: word
        words:
          - 'NOT_SIGNING'

    extractors:
      - type: dsl
        dsl:
          - 'hostedzone + " DNSSEC Signing for Route 53 Hosted Zones is Disabled"'
# digest: 4a0a004730450220045aab745aaa0e4f28c572d21afb2982e084a0f6a58236fe422e6e2aa7795b2c022100ba81371510b3f4573f1e87ca23ba3c842ccc68db6a519296132e8d4e1330fa9f:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_route53-dnssec-signing-disabled-dnssec-signing-for-route-53-hosted-zones-disabled.yaml`](../../pocs/2025/2025_route53-dnssec-signing-disabled-dnssec-signing-for-route-53-hosted-zones-disabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/route53/route53-dnssec-signing-disabled.yaml
- https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/dns-configuring-dnssec-disable.html
- https://repost.aws/questions/QUBqdF42Y5RKOwoFG9168qmQ/forcefully-disable-dnssec-for-route53-domain
- https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/dns-configuring-dnssec.html
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/Route53/enable-dnssec-signing.html
- https://oneuptime.com/blog/post/2026-01-15-dnssec-aws-route53/view
- https://www.pulumi.com/registry/packages/aws/api-docs/route53/hostedzonednssec/
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/aws-policies/aws-networking-policies/bc-aws-2-38
- https://www.binadox.com/blog/binadox-article-enable-dnssec-signing/
- https://stackoverflow.com/questions/78292231/disabling-dnssec-route53
- https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/dns-configuring-dnssec-troubleshoot.html
