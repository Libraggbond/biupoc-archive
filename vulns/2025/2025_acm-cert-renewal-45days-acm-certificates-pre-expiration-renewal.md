---
title: 'acm-cert-renewal-45days: ACM Certificates Pre-expiration Renewal'
cve: ''
severity: 中危
type: ''
vendor: ''
product: acm-cert-renewal-45days
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/acm/acm-cert-renewal-45days.yaml
biupoc_url: https://poc.biu.life/ti/VyvuAP8dxQaRAJxgLl1ze4hKKRO5qOJ6o0Pv_K-VVL6vFXoGEzhqSD8xFvUI47B4nMp5z1AUjgy4nYlJjSYhE9Qh-YXJdz5g7fk9XBzDVA6gbsw
references:
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/ACM/certificate-expires-in-45-days.html
- https://docs.aws.amazon.com/acm/latest/userguide/managed-renewal.html
- https://www.binadox.com/blog/binadox-article-certificate-expires-in-45-days/
- https://aws.amazon.com/about-aws/whats-new/2026/02/aws-certificate-manager-updates-default/
- https://repost.aws/knowledge-center/acm-dns-certificate-renewal
- https://cloud-kb.sentinelone.com/upcoming-acm-certificates-expiry
- https://docs.codeocean.com/admin-guide/the-admin-dashboard/acm-certificate-renewal
- https://docs.aws.amazon.com/acm/latest/userguide/email-renewal-validation.html
- https://repost.aws/knowledge-center/acm-notification-certificate-renewal
- https://docs.aws.amazon.com/acm/latest/userguide/check-certificate-renewal-status.html
---

# acm-cert-renewal-45days: ACM Certificates Pre-expiration Renewal

> 数据来源：[BiuPoC](https://poc.biu.life/ti/VyvuAP8dxQaRAJxgLl1ze4hKKRO5qOJ6o0Pv_K-VVL6vFXoGEzhqSD8xFvUI47B4nMp5z1AUjgy4nYlJjSYhE9Qh-YXJdz5g7fk9XBzDVA6gbsw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：acm-cert-renewal-45days
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure AWS ACM SSL/TLS certificates are renewed at least 45 days before expiration to prevent service disruptions.

## PoC

```yaml
id: acm-cert-renewal-45days
info:
  name: ACM Certificates Pre-expiration Renewal
  author: princechaddha
  severity: medium
  description: |
    Ensure AWS ACM SSL/TLS certificates are renewed at least 45 days before expiration to prevent service disruptions.
  impact: |
    Failure to renew certificates timely may lead to expired certificates causing service access issues or downtimes.
  remediation: |
    Set up Amazon CloudWatch to monitor ACM certificate expiration and automate renewal notifications or processes.
  reference:
    - https://docs.aws.amazon.com/acm/latest/userguide/acm-renewal.html
  metadata:
    max-request: 2
  tags: cloud,devops,aws,amazon,acm,aws-cloud-config
variables:
  region: "us-east-1"

flow: |
  code(1)
  for(let arns of iterate(template.certificatearns)){
    set("certificatearn", arns)
    code(2)
  }

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: |
      aws acm list-certificates --region $region --certificate-statuses ISSUED --query 'CertificateSummaryList[*].CertificateArn' --output json

    extractors:
      - type: json
        name: certificatearns
        internal: true
        json:
          - '.CertificateSummaryList[] | .CertificateArn'

  - engine:
      - sh
      - bash
    source: |
         aws acm describe-certificate --region $region --certificate-arn $certificatearn --query 'Certificate.[NotAfter, CertificateArn]' --output json | jq -r 'select((.[0] | fromdateiso8601 | mktime) - (now | mktime) < (45 * 86400)) | .[1]'

    extractors:
      - type: regex # type of the extractor
        name: certificate
        internal: true
        regex:
          - '^arn.*'

      - type: dsl
        dsl:
          - '"The AWS ACM Certificate " + certificate +" is about to expire in 30 days"'
# digest: 4b0a00483046022100afa1e5b4ba6aeef0412564db36b6a727b3b10a17c6e90c745eaa7bf211398e18022100c5777c658dfc8695d06f6583b161f77b996454b09af2203bb799d85034fe6e12:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_acm-cert-renewal-45days-acm-certificates-pre-expiration-renewal.yaml`](../../pocs/2025/2025_acm-cert-renewal-45days-acm-certificates-pre-expiration-renewal.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/acm/acm-cert-renewal-45days.yaml
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/ACM/certificate-expires-in-45-days.html
- https://docs.aws.amazon.com/acm/latest/userguide/managed-renewal.html
- https://www.binadox.com/blog/binadox-article-certificate-expires-in-45-days/
- https://aws.amazon.com/about-aws/whats-new/2026/02/aws-certificate-manager-updates-default/
- https://repost.aws/knowledge-center/acm-dns-certificate-renewal
- https://cloud-kb.sentinelone.com/upcoming-acm-certificates-expiry
- https://docs.codeocean.com/admin-guide/the-admin-dashboard/acm-certificate-renewal
- https://docs.aws.amazon.com/acm/latest/userguide/email-renewal-validation.html
- https://repost.aws/knowledge-center/acm-notification-certificate-renewal
- https://docs.aws.amazon.com/acm/latest/userguide/check-certificate-renewal-status.html
