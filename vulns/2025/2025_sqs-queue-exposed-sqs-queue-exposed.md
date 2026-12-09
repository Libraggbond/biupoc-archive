---
title: 'sqs-queue-exposed: SQS Queue Exposed'
cve: ''
severity: 高危
type: ''
vendor: ''
product: SQS
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/sqs/sqs-queue-exposed.yaml
biupoc_url: https://poc.biu.life/ti/Hn_tib_BJ09PMFKR_APclxnU10OoNLoe2BKfDctV6z9m-M6Lzm6MbELAsvoCjiUxOPINw2I
references:
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/SQS/sqs-queue-exposed.html
- https://docs.datadoghq.com/security/code_security/iac_security/iac_rules/terraform/aws/sqs_queue_exposed/
- https://www.binadox.com/blog/binadox-article-sqs-queue-exposed/
- https://docs.kics.io/2.0.1/queries/ansible-queries/aws/86b0efa7-4901-4edd-a37a-c034bec6645a/
- https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-security-best-practices.html
- https://rodelllemit.medium.com/aws-pentesting-abusing-overly-permissive-sqs-queue-156297205afe
- https://securitylabs.datadoghq.com/cloud-security-atlas/vulnerabilities/sqs-topic-public-resource-policy/
- https://www.stream.security/rules/ensure-sqs-is-not-publicly-accessible
- https://orca.security/resources/blog/sqs-queue-with-public-access/
- https://ismsguy.medium.com/identify-aws-resources-exposed-to-the-world-using-cloud-custodian-dc0fd486c73d
---

# sqs-queue-exposed: SQS Queue Exposed

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Hn_tib_BJ09PMFKR_APclxnU10OoNLoe2BKfDctV6z9m-M6Lzm6MbELAsvoCjiUxOPINw2I) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：SQS
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Identify any publicly accessible Amazon SQS queues and update their permissions in order to protect against unauthorized users.

## PoC

```yaml
id: sqs-queue-exposed

info:
  name: SQS Queue Exposed
  author: DhiyaneshDK
  severity: high
  description: |
    Identify any publicly accessible Amazon SQS queues and update their permissions in order to protect against unauthorized users.
  impact: |
    Exposing an SQS Queue can lead to unauthorized access, allowing attackers to intercept, delete, or manipulate messages, disrupting application workflows.
  remediation: |
    Restrict access to the SQS Queue using IAM policies, ensuring only authorized users and services have necessary permissions, and enable server-side encryption for data protection.
  reference:
    - https://www.trendmicro.com/cloudoneconformity-staging/knowledge-base/aws/SQS/sqs-queue-exposed.html
    - https://docs.aws.amazon.com/AmazonS3/latest/dev/UsingKMSEncryption.html
  tags: cloud,devops,aws,amazon,sqs,aws-cloud-config

variables:
  region: "us-west-2"

flow: |
  code(1)
  for(let QueueUrls of iterate(template.queueurls)){
    set("queueurl", QueueUrls)
    code(2)
  }

self-contained: true

code:
  - engine:
      - sh
      - bash
    source: |
      aws sqs list-queues --region $region --query 'QueueUrls[*]' --output json

    extractors:
      - type: json
        name: queueurls
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
        aws sqs get-queue-attributes --region $region --queue-url $queueurl --attribute-names "Policy" --query 'Attributes.Policy' --output json

    matchers:
      - type: word
        words:
          - '"AWS": "*"'

    extractors:
      - type: dsl
        dsl:
          - '"SQS Queue " + queueurl + " is Exposed"'
# digest: 4b0a00483046022100a38adb8365e2b1af5657b39475128387e45e8e7fe459e01c4dd6e38151ff209f022100f30d99e73587bfb138921cef53734d1921d682b29ba858353dc5ed8bf9693be0:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_sqs-queue-exposed-sqs-queue-exposed.yaml`](../../pocs/2025/2025_sqs-queue-exposed-sqs-queue-exposed.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/sqs/sqs-queue-exposed.yaml
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/SQS/sqs-queue-exposed.html
- https://docs.datadoghq.com/security/code_security/iac_security/iac_rules/terraform/aws/sqs_queue_exposed/
- https://www.binadox.com/blog/binadox-article-sqs-queue-exposed/
- https://docs.kics.io/2.0.1/queries/ansible-queries/aws/86b0efa7-4901-4edd-a37a-c034bec6645a/
- https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-security-best-practices.html
- https://rodelllemit.medium.com/aws-pentesting-abusing-overly-permissive-sqs-queue-156297205afe
- https://securitylabs.datadoghq.com/cloud-security-atlas/vulnerabilities/sqs-topic-public-resource-policy/
- https://www.stream.security/rules/ensure-sqs-is-not-publicly-accessible
- https://orca.security/resources/blog/sqs-queue-with-public-access/
- https://ismsguy.medium.com/identify-aws-resources-exposed-to-the-world-using-cloud-custodian-dc0fd486c73d
