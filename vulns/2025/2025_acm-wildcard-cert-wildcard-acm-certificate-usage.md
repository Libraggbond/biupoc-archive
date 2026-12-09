---
title: 'acm-wildcard-cert: Wildcard ACM Certificate Usage'
cve: ''
severity: 低危
type: ''
vendor: ''
product: acm-wildwild-cert
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/acm/acm-wildcard-cert.yaml
biupoc_url: https://poc.biu.life/ti/gpuXz7hab0fk0uZJqreAvHGdqx7_d5FsjM1MEXR2t9bbUzvFg9H8eFzri6AvA-epRreY6iRADXScAoLrrFKrwQh5
references:
- https://docs.aws.amazon.com/acm/latest/userguide/acm-certificate-characteristics.html
- https://repost.aws/questions/QUmXOumWKXR7uQVXvAyKWnZQ/aws-wildcard-certificate
- https://medium.com/@sam.robley/create-a-wildcard-certificate-in-acm-for-cloudfront-2f5c0b906331
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/aws-policies/aws-networking-policies/bc-aws-2-71
- https://serverfault.com/questions/966466/any-drawbacks-to-aws-certificate-manager-wildcard-certificates
- https://docs.aws.amazon.com/acm/latest/userguide/acm-overview.html
- https://stackoverflow.com/questions/47811149/wildcard-for-second-level-subdomain
- https://oneuptime.com/blog/post/2026-02-12-request-manage-ssl-tls-certificates-acm/view
---

# acm-wildcard-cert: Wildcard ACM Certificate Usage

> 数据来源：[BiuPoC](https://poc.biu.life/ti/gpuXz7hab0fk0uZJqreAvHGdqx7_d5FsjM1MEXR2t9bbUzvFg9H8eFzri6AvA-epRreY6iRADXScAoLrrFKrwQh5) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：acm-wildwild-cert
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure ACM certificates for specific domain names are used over wildcard certificates to adhere to best security practices, providing unique private keys for each domain/subdomain.

## PoC

```yaml
id: acm-wildcard-cert
info:
  name: Wildcard ACM Certificate Usage
  author: princechaddha
  severity: low
  description: |
    Ensure ACM certificates for specific domain names are used over wildcard certificates to adhere to best security practices, providing unique private keys for each domain/subdomain.
  impact: |
    Using wildcard certificates can expose your AWS environment to increased risk by potentially allowing unauthorized subdomains to be protected under the same certificate, reducing the granularity of access control and increasing the blast radius in the event of a key compromise.
  remediation: |
    Replace wildcard ACM certificates with single domain name certificates for each domain/subdomain within your AWS account. This enhances security by ensuring each domain/subdomain has its own unique private key and certificate.
  reference:
    - https://docs.aws.amazon.com/acm/latest/userguide/acm-certificate.html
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
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
         aws acm describe-certificate --region $region --certificate-arn $certificatearn --query 'Certificate.DomainName'

    matchers:
      - type: word
        words:
          - "*."

    extractors:
      - type: dsl
        dsl:
          - 'certificatearn + " AWS ACM certificate is a wildcard certificate"'
# digest: 4b0a00483046022100dbca7d2794c441a99df146a95cbce9fbdab400e333759e871cc37e8a268dd285022100f1d219c3674cb0992bbbbdd52439f972c0673e313ac4923ef82b226077cbc405:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_acm-wildcard-cert-wildcard-acm-certificate-usage.yaml`](../../pocs/2025/2025_acm-wildcard-cert-wildcard-acm-certificate-usage.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/acm/acm-wildcard-cert.yaml
- https://docs.aws.amazon.com/acm/latest/userguide/acm-certificate-characteristics.html
- https://repost.aws/questions/QUmXOumWKXR7uQVXvAyKWnZQ/aws-wildcard-certificate
- https://medium.com/@sam.robley/create-a-wildcard-certificate-in-acm-for-cloudfront-2f5c0b906331
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/aws-policies/aws-networking-policies/bc-aws-2-71
- https://serverfault.com/questions/966466/any-drawbacks-to-aws-certificate-manager-wildcard-certificates
- https://docs.aws.amazon.com/acm/latest/userguide/acm-overview.html
- https://stackoverflow.com/questions/47811149/wildcard-for-second-level-subdomain
- https://oneuptime.com/blog/post/2026-02-12-request-manage-ssl-tls-certificates-acm/view
