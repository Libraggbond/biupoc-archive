---
title: 'acm-cert-validation: ACM Certificate Validation Check'
cve: ''
severity: 中危
type: ''
vendor: ''
product: ACM Cert Validation
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/acm/acm-cert-validation.yaml
biupoc_url: https://poc.biu.life/ti/1-kB9fMp7V-_xvLDCeC1-BMFBq-HtuB_E0yK58sWzRPIuuyBEW0xmibwZo1_vSEhtjoEWd4uA2ThnG-gy2PEDz0mV9o
references:
- https://github.com/trek10inc/acm-cert-validation
- https://docs.aws.amazon.com/acm/latest/userguide/dns-validation.html
- https://avd.aquasec.com/misconfig/aws/acm/acm-certificate-validation/
- https://registry.terraform.io/providers/hashicorp/aws/latest/docs/resources/acm_certificate_validation
- https://docs.aws.amazon.com/acm/latest/userguide/domain-ownership-validation.html
- https://repost.aws/knowledge-center/route-53-validate-acm-certificates
- https://github.com/terraform-aws-modules/terraform-aws-acm
- https://github.com/dylburger/create-and-validate-acm-certificate
- https://github.com/azavea/terraform-aws-acm-certificate
- https://github.com/cloudsploit/security-remediation-guides/blob/master/en/aws/acm/acm-certificate-validation.md
---

# acm-cert-validation: ACM Certificate Validation Check

> 数据来源：[BiuPoC](https://poc.biu.life/ti/1-kB9fMp7V-_xvLDCeC1-BMFBq-HtuB_E0yK58sWzRPIuuyBEW0xmibwZo1_vSEhtjoEWd4uA2ThnG-gy2PEDz0mV9o) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：ACM Cert Validation
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure ACM SSL/TLS certificates are properly validated during issue or renewal, indicating secure communication channels.

## PoC

```yaml
id: acm-cert-validation
info:
  name: ACM Certificate Validation Check
  author: princechaddha
  severity: medium
  description: |
    Ensure ACM SSL/TLS certificates are properly validated during issue or renewal, indicating secure communication channels.
  impact: |
    Lack of validation may allow unauthorized certificates, leading to potential man-in-the-middle attacks or data breaches.
  remediation: |
    Use AWS ACM for certificate provisioning and ensure domain validation steps are correctly followed for each certificate issued or renewed.
  reference:
    - https://docs.aws.amazon.com/acm/latest/userguide/gs-acm-validate.html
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
      aws acm list-certificates --region $region --output json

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
         aws acm describe-certificate --region $region --certificate-arn $certificatearn --query 'Certificate.Status'

    matchers:
      - type: word
        words:
          - "PENDING_VALIDATION"

    extractors:
      - type: dsl
        dsl:
          - '"The issue/renewal request for " + certificatearn + " SSL/TLS certificate was not validated"'
# digest: 4b0a004830460221009c4c06dcc6415ac0bc7fc6357f399c97951c8c2af78cfd03f46c903b41586eb6022100e250115449f872d9360678566e7f3457e86e96cb1ad4f24007deb8309f810b3d:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_acm-cert-validation-acm-certificate-validation-check.yaml`](../../pocs/2025/2025_acm-cert-validation-acm-certificate-validation-check.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/acm/acm-cert-validation.yaml
- https://github.com/trek10inc/acm-cert-validation
- https://docs.aws.amazon.com/acm/latest/userguide/dns-validation.html
- https://avd.aquasec.com/misconfig/aws/acm/acm-certificate-validation/
- https://registry.terraform.io/providers/hashicorp/aws/latest/docs/resources/acm_certificate_validation
- https://docs.aws.amazon.com/acm/latest/userguide/domain-ownership-validation.html
- https://repost.aws/knowledge-center/route-53-validate-acm-certificates
- https://github.com/terraform-aws-modules/terraform-aws-acm
- https://github.com/dylburger/create-and-validate-acm-certificate
- https://github.com/azavea/terraform-aws-acm-certificate
- https://github.com/cloudsploit/security-remediation-guides/blob/master/en/aws/acm/acm-certificate-validation.md
