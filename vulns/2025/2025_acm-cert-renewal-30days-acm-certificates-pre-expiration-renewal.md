---
title: 'acm-cert-renewal-30days: ACM Certificates Pre-expiration Renewal'
cve: ''
severity: 中危
type: ''
vendor: ''
product: ACM Certificates
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/acm/acm-cert-renewal-30days.yaml
biupoc_url: https://poc.biu.life/ti/aPaO0pSEr5L1L7BxKFDJeN_tX0_0jo2FdiXvqUQgFx_9AJtSrogaSGmKfKtGeGKpJomMKKbhNBmXFhua00F3Qa4rUWHN4vXyyoP5UhdyDgCX6Zo
references:
- https://docs.aws.amazon.com/acm/latest/userguide/managed-renewal.html
- https://docs.datadoghq.com/security/default_rules/mpg-nle-oki/
- https://repost.aws/knowledge-center/acm-dns-certificate-renewal
- https://cloud-kb.sentinelone.com/upcoming-acm-certificates-expiry
- https://www.clouddefense.ai/compliance-rules/cisa-cyber-essentials/data/acm-certificate-expires-30-days
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/ACM/
- https://docs.aws.amazon.com/acm/latest/userguide/email-renewal-validation.html
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/ACM/certificate-expires-in-45-days.html
- https://hybrid-analysis.com/sample/dec8e3183920ad76210aa23407b2597e6cc196f5c5c1f45ffb71cd4bb29bfcc0/6643aae92a50622575023fb3
- https://mygit.osfipin.com/release/152181209
---

# acm-cert-renewal-30days: ACM Certificates Pre-expiration Renewal

> 数据来源：[BiuPoC](https://poc.biu.life/ti/aPaO0pSEr5L1L7BxKFDJeN_tX0_0jo2FdiXvqUQgFx_9AJtSrogaSGmKfKtGeGKpJomMKKbhNBmXFhua00F3Qa4rUWHN4vXyyoP5UhdyDgCX6Zo) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：ACM Certificates
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure AWS ACM SSL/TLS certificates are renewed at least 30 days before expiration to prevent service disruptions.

## PoC

```yaml
id: acm-cert-renewal-30days
info:
  name: ACM Certificates Pre-expiration Renewal
  author: princechaddha
  severity: medium
  description: |
    Ensure AWS ACM SSL/TLS certificates are renewed at least 30 days before expiration to prevent service disruptions.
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
         aws acm describe-certificate --region $region --certificate-arn $certificatearn --query 'Certificate.[NotAfter, CertificateArn]' --output json | jq -r 'select((.[0] | fromdateiso8601 | mktime) - (now | mktime) < (30 * 86400)) | .[1]'

    extractors:
      - type: regex # type of the extractor
        name: certificate
        internal: true
        regex:
          - '^arn.*'

      - type: dsl
        dsl:
          - '"The AWS ACM Certificate " + certificate +" is about to expire in 30 days"'
# digest: 490a004630440220243fb2914333499fae730b472688256b5a3efec50ba804e061787fe3e4ca514402204e288a97312494ca3b200361da1cac4bf86c99217569211c89a30c226389e960:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_acm-cert-renewal-30days-acm-certificates-pre-expiration-renewal.yaml`](../../pocs/2025/2025_acm-cert-renewal-30days-acm-certificates-pre-expiration-renewal.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/acm/acm-cert-renewal-30days.yaml
- https://docs.aws.amazon.com/acm/latest/userguide/managed-renewal.html
- https://docs.datadoghq.com/security/default_rules/mpg-nle-oki/
- https://repost.aws/knowledge-center/acm-dns-certificate-renewal
- https://cloud-kb.sentinelone.com/upcoming-acm-certificates-expiry
- https://www.clouddefense.ai/compliance-rules/cisa-cyber-essentials/data/acm-certificate-expires-30-days
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/ACM/
- https://docs.aws.amazon.com/acm/latest/userguide/email-renewal-validation.html
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/ACM/certificate-expires-in-45-days.html
- https://hybrid-analysis.com/sample/dec8e3183920ad76210aa23407b2597e6cc196f5c5c1f45ffb71cd4bb29bfcc0/6643aae92a50622575023fb3
- https://mygit.osfipin.com/release/152181209
