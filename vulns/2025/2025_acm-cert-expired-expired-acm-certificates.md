---
title: 'acm-cert-expired: Expired ACM Certificates'
cve: ''
severity: 高危
type: ''
vendor: ''
product: acm
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/acm/acm-cert-expired.yaml
biupoc_url: https://poc.biu.life/ti/bNAto_V0rjllxf3mCF3gZcqEkHNRPC1m1x5s0DQgiwCnV6uYGPtFBQ2bO3OFJ8VV6O6_8ZH9pBWMmjl6
references:
- https://docs.aws.amazon.com/acm/latest/userguide/managed-renewal.html
- https://repost.aws/questions/QUo3qZnT7BQoqsi3nD5MCAvw/is-it-possible-to-renew-an-expired-certificate
- https://docs.aws.amazon.com/acm/latest/userguide/check-certificate-renewal-status.html
- https://docs.codeocean.com/admin-guide/the-admin-dashboard/acm-certificate-renewal
- https://avd.aquasec.com/misconfig/aws/acm/acm-certificate-expiry/
- https://repost.aws/knowledge-center/acm-dns-certificate-renewal
- https://orca.security/resources/blog/expired-acm-certificate/
- https://docs.aws.amazon.com/config/latest/developerguide/acm-certificate-expiration-check.html
- https://www.binadox.com/blog/binadox-article-expired-certificate/
- https://discuss.hashicorp.com/t/how-to-handle-expiration-of-aws-acm-certificate-resources/4726
---

# acm-cert-expired: Expired ACM Certificates

> 数据来源：[BiuPoC](https://poc.biu.life/ti/bNAto_V0rjllxf3mCF3gZcqEkHNRPC1m1x5s0DQgiwCnV6uYGPtFBQ2bO3OFJ8VV6O6_8ZH9pBWMmjl6) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：acm
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure removal of expired SSL/TLS certificates in AWS Certificate Manager to comply with Amazon Security Best Practices.

## PoC

```yaml
id: acm-cert-expired
info:
  name: Expired ACM Certificates
  author: princechaddha
  severity: high
  description: |
    Ensure removal of expired SSL/TLS certificates in AWS Certificate Manager to comply with Amazon Security Best Practices.
  impact: |
    Expired certificates can lead to service interruptions and expose applications to man-in-the-middle attacks.
  remediation: |
    Regularly review ACM for expired certificates and delete them or replace with updated versions.
  reference:
    - https://docs.aws.amazon.com/acm/latest/userguide/acm-certificate.html
  tags: cloud,devops,aws,amazon,acm,aws-cloud-config

variables:
  region: "us-east-1"

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: |
      aws acm list-certificates --region $region --certificate-statuses EXPIRED

    matchers:
      - type: word
        words:
          - 'CertificateArn'

    extractors:
      - type: json
        name: certificatearn
        json:
          - '.CertificateSummaryList[] | .CertificateArn'

      - type: dsl
        dsl:
          - 'region + " AWS region have expired SSL/TLS certificates"'
# digest: 4a0a0047304502207c3e71e79a28c959cf8f3595a0f9e9ec0d767a45145e7ad17689021ba4f696ed022100a2e40286c09afd8ef29dac3b6de54a7ecc1fd0475655955f7a25fc6b1c9864d9:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_acm-cert-expired-expired-acm-certificates.yaml`](../../pocs/2025/2025_acm-cert-expired-expired-acm-certificates.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/acm/acm-cert-expired.yaml
- https://docs.aws.amazon.com/acm/latest/userguide/managed-renewal.html
- https://repost.aws/questions/QUo3qZnT7BQoqsi3nD5MCAvw/is-it-possible-to-renew-an-expired-certificate
- https://docs.aws.amazon.com/acm/latest/userguide/check-certificate-renewal-status.html
- https://docs.codeocean.com/admin-guide/the-admin-dashboard/acm-certificate-renewal
- https://avd.aquasec.com/misconfig/aws/acm/acm-certificate-expiry/
- https://repost.aws/knowledge-center/acm-dns-certificate-renewal
- https://orca.security/resources/blog/expired-acm-certificate/
- https://docs.aws.amazon.com/config/latest/developerguide/acm-certificate-expiration-check.html
- https://www.binadox.com/blog/binadox-article-expired-certificate/
- https://discuss.hashicorp.com/t/how-to-handle-expiration-of-aws-acm-certificate-resources/4726
