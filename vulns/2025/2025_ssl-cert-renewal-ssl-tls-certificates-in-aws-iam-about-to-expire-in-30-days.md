---
title: 'ssl-cert-renewal: SSL/TLS Certificates in AWS IAM about to expire in 30 days'
cve: ''
severity: 中危
type: ''
vendor: ''
product: ssl-cert-renewal
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/iam/ssl-cert-renewal.yaml
biupoc_url: https://poc.biu.life/ti/LB8aE8syMcS7Xu_AVqDLZhH2CuiC2Q6widYCFNkKdnoxUFfaeV3QmahoG2pqShO2Gk6uNKkUvv48D1mMbBmkig40KCFCm1EXkfSVEqpkDNWyQDwAy1lI7cZMWLfC1EVr
references:
- https://www.binadox.com/blog/binadox-article-ssl-tls-certificate-expiry-30-days/
- https://docs.datadoghq.com/security/default_rules/qrd-odv-n89/
- https://docs.aws.amazon.com/config/latest/developerguide/iam-server-certificate-expiration-check.html
- https://www.binadox.com/blog/binadox-article-ssl-tls-certificate-expiry-7-days/
- https://cloud-kb.sentinelone.com/upcoming-acm-certificates-expiry
- https://docs.aws.amazon.com/singlesignon/latest/userguide/certexpirationindicators.html
- https://aws.amazon.com/about-aws/whats-new/2026/02/aws-certificate-manager-updates-default/
- https://github.com/flexera-public/policy_templates/blob/master/security/aws/iam_expired_ssl_certs/README.md
- https://medium.com/@amittidke/remove-ssl-certificates-stored-in-iam-150121d9ed9
- https://www.binadox.com/blog/binadox-article-expired-ssl-tls-certificate/
---

# ssl-cert-renewal: SSL/TLS Certificates in AWS IAM about to expire in 30 days

> 数据来源：[BiuPoC](https://poc.biu.life/ti/LB8aE8syMcS7Xu_AVqDLZhH2CuiC2Q6widYCFNkKdnoxUFfaeV3QmahoG2pqShO2Gk6uNKkUvv48D1mMbBmkig40KCFCm1EXkfSVEqpkDNWyQDwAy1lI7cZMWLfC1EVr) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：ssl-cert-renewal
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checks if SSL/TLS certificates in AWS IAM are set for renewal 30 days before expiration.

## PoC

```yaml
id: ssl-cert-renewal
info:
  name: SSL/TLS Certificates in AWS IAM about to expire in 30 days
  author: princechaddha
  severity: medium
  description: |
    Checks if SSL/TLS certificates in AWS IAM are set for renewal 30 days before expiration.
  reference:
    - https://docs.aws.amazon.com/cli/latest/reference/iam/get-account-password-policy.html
  tags: cloud,devops,aws,amazon,iam,ssl,tls,aws-cloud-config

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: |
      aws iam list-server-certificates | jq -r '.ServerCertificateMetadataList[] | select(.Expiration | fromdateiso8601 - now < (30 * 86400)) | .ServerCertificateName'

    extractors:
      - type: regex
        name: certificate
        internal: true
        regex:
          - '\b[a-zA-Z0-9]+\b'

      - type: dsl
        dsl:
          - 'certificate + " Certificate is about to expire in 30 days"'
# digest: 490a0046304402207ceeaa999c2242c73703b6d92780253e90b295714742d8b24f2834da80a1fed8022011df83ed05a900328336163cfa94797a8f2f989431f7cec5d20abf3572114ad7:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_ssl-cert-renewal-ssl-tls-certificates-in-aws-iam-about-to-expire-in-30-days.yaml`](../../pocs/2025/2025_ssl-cert-renewal-ssl-tls-certificates-in-aws-iam-about-to-expire-in-30-days.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/iam/ssl-cert-renewal.yaml
- https://www.binadox.com/blog/binadox-article-ssl-tls-certificate-expiry-30-days/
- https://docs.datadoghq.com/security/default_rules/qrd-odv-n89/
- https://docs.aws.amazon.com/config/latest/developerguide/iam-server-certificate-expiration-check.html
- https://www.binadox.com/blog/binadox-article-ssl-tls-certificate-expiry-7-days/
- https://cloud-kb.sentinelone.com/upcoming-acm-certificates-expiry
- https://docs.aws.amazon.com/singlesignon/latest/userguide/certexpirationindicators.html
- https://aws.amazon.com/about-aws/whats-new/2026/02/aws-certificate-manager-updates-default/
- https://github.com/flexera-public/policy_templates/blob/master/security/aws/iam_expired_ssl_certs/README.md
- https://medium.com/@amittidke/remove-ssl-certificates-stored-in-iam-150121d9ed9
- https://www.binadox.com/blog/binadox-article-expired-ssl-tls-certificate/
