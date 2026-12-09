---
title: 'iam-expired-ssl: Remove Expired SSL/TLS Certificates in AWS IAM'
cve: ''
severity: 高危
type: ''
vendor: ''
product: AWS IAM
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/iam/iam-expired-ssl.yaml
biupoc_url: https://poc.biu.life/ti/ZUeTw5YMQn6qnPbls29qI3ot0yCDRflAQiJblazngaAItXvt8gx8m6LycM-J4cijCxRuNigcstKX7Xf8aI7mjfVjFOgULBM0XRlBfJrp840z1cc
references:
- https://www.plerion.com/cloud-knowledge-base/ensure-expired-ssl-tls-certificates-in-aws-iam-are-removed
- https://docs.datadoghq.com/security/default_rules/659-w20-jub/
- https://www.binadox.com/blog/binadox-article-expired-ssl-tls-certificate/
- https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_server-certs.html
- https://docs.aws.amazon.com/config/latest/developerguide/iam-server-certificate-expiration-check.html
- https://github.com/flexera-public/policy_templates/blob/master/security/aws/iam_expired_ssl_certs/README.md
- https://medium.com/@amittidke/remove-ssl-certificates-stored-in-iam-150121d9ed9
- https://www.tenable.com/audits/items/CIS_Amazon_Web_Services_Foundations_v1.3.0_L1.audit:a484cec9d8d49aef49852a73d0cbeaae
- https://guides.spectralops.io/docs/d9_aws_cry_56
- https://fixinventory.org/edge/how-to-guides/security/access-management/find-expired-aws-iam-server-certificates
---

# iam-expired-ssl: Remove Expired SSL/TLS Certificates in AWS IAM

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ZUeTw5YMQn6qnPbls29qI3ot0yCDRflAQiJblazngaAItXvt8gx8m6LycM-J4cijCxRuNigcstKX7Xf8aI7mjfVjFOgULBM0XRlBfJrp840z1cc) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：AWS IAM
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checks for expired SSL/TLS certificates from AWS IAM

## PoC

```yaml
id: iam-expired-ssl
info:
  name: Remove Expired SSL/TLS Certificates in AWS IAM
  author: princechaddha
  severity: high
  description: |
    Checks for expired SSL/TLS certificates from AWS IAM
  reference:
    - https://docs.aws.amazon.com/cli/latest/reference/iam/list-server-certificates.html
  tags: cloud,devops,aws,amazon,iam,ssl,aws-cloud-config

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: |
      aws iam list-server-certificates | jq -r '.ServerCertificateMetadataList[] | select(.Expiration | fromdateiso8601 < now) | .ServerCertificateName'

    extractors:
      - type: regex
        name: certificate
        internal: true
        regex:
          - '\b[a-zA-Z0-9]+\b'

      - type: dsl
        dsl:
          - 'certificate + " Certificate is expired in your AWS account"'
# digest: 490a00463044022059ac4f9219e64810790d41ca393d51de01a079833df0edebb382504c04e4bf4a022000f7b6d93b12090a69721751a99fd93d116dd9604d349e9883d9c7c819b66a82:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_iam-expired-ssl-remove-expired-ssl-tls-certificates-in-aws-iam.yaml`](../../pocs/2025/2025_iam-expired-ssl-remove-expired-ssl-tls-certificates-in-aws-iam.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/iam/iam-expired-ssl.yaml
- https://www.plerion.com/cloud-knowledge-base/ensure-expired-ssl-tls-certificates-in-aws-iam-are-removed
- https://docs.datadoghq.com/security/default_rules/659-w20-jub/
- https://www.binadox.com/blog/binadox-article-expired-ssl-tls-certificate/
- https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_server-certs.html
- https://docs.aws.amazon.com/config/latest/developerguide/iam-server-certificate-expiration-check.html
- https://github.com/flexera-public/policy_templates/blob/master/security/aws/iam_expired_ssl_certs/README.md
- https://medium.com/@amittidke/remove-ssl-certificates-stored-in-iam-150121d9ed9
- https://www.tenable.com/audits/items/CIS_Amazon_Web_Services_Foundations_v1.3.0_L1.audit:a484cec9d8d49aef49852a73d0cbeaae
- https://guides.spectralops.io/docs/d9_aws_cry_56
- https://fixinventory.org/edge/how-to-guides/security/access-management/find-expired-aws-iam-server-certificates
