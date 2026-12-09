---
title: 'sqs-encryption-disabled: Queue Server Side Encryption - Disabled'
cve: ''
severity: 高危
type: ''
vendor: ''
product: sqs
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/sqs/sqs-encryption-disabled.yaml
biupoc_url: https://poc.biu.life/ti/ICC7-eyP5wgOvOTxX01GK6dRWDJH9wMmLhaVoXpFOc1uhHQ53l9XGD5j916NxTCBdhzM-2hzynkFiFqYN7zcDGpxdZEcrGzV9V-JbQ
references:
- https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-configure-sse-existing-queue.html
- https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-configure-sqs-sse-queue.html
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/aws-policies/aws-general-policies/general-16-encrypt-sqs-queue
- https://medium.com/@leocherian/sqs-server-side-encryption-ae3fa70ad2c3
- https://hub.prowler.com/check/sqs_queues_server_side_encryption_enabled
- https://sourcery.ai/vulnerabilities/aws-sqs-encryption-missing
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/SQS/server-side-encryption.html
- https://docs.datadoghq.com/security/code_security/iac_security/iac_rules/terraform/aws/sqs_with_sse_disabled/
- http://docs.kics.io/2.1.9/queries/terraform-queries/aws/6e8849c1-3aa7-40e3-9063-b85ee300f29f/
- https://aws.amazon.com/blogs/compute/announcing-server-side-encryption-with-amazon-simple-queue-service-managed-encryption-keys-sse-sqs-by-default/
- https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-server-side-encryption.html
---

# sqs-encryption-disabled: Queue Server Side Encryption - Disabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ICC7-eyP5wgOvOTxX01GK6dRWDJH9wMmLhaVoXpFOc1uhHQ53l9XGD5j916NxTCBdhzM-2hzynkFiFqYN7zcDGpxdZEcrGzV9V-JbQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：sqs
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that your Amazon Simple Queue Service (SQS) queues are protecting the contents of their messages with Server-Side Encryption (SSE). Amazon SQS service uses a KMS Customer Master Key (CMK) to generate data keys required for the encryption/decryption process of the SQS messages.

## PoC

```yaml
id: sqs-encryption-disabled

info:
  name: Queue Server Side Encryption - Disabled
  author: DhiyaneshDK
  severity: high
  description: |
    Ensure that your Amazon Simple Queue Service (SQS) queues are protecting the contents of their messages with Server-Side Encryption (SSE). Amazon SQS service uses a KMS Customer Master Key (CMK) to generate data keys required for the encryption/decryption process of the SQS messages.
  impact: |
    Disabling Queue Server-Side Encryption exposes sensitive data to unauthorized access and increases the risk of data breaches.
  remediation: |
    Enable Server-Side Encryption (SSE) on the queue to protect sensitive data by encrypting it at rest using AWS KMS.
  reference:
    - https://www.trendmicro.com/cloudoneconformity-staging/knowledge-base/aws/SQS/server-side-encryption.html
    - http://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-configure-sse-existing-queue.html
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
        aws sqs get-queue-attributes --region $region --queue-url $queueurl --attribute-names "SqsManagedSseEnabled" "KmsMasterKeyId" --query 'Attributes' --output json

    matchers:
      - type: word
        words:
          - '"SqsManagedSseEnabled": "false"'

    extractors:
      - type: dsl
        dsl:
          - '"Queue Server Side Encryption " + queueurl + " is Disabled"'
# digest: 4a0a00473045022100add4bb0534387a1392f03de5f86fd268077efd76a14fa1705978154aa6ac94a10220565f20399af089acb9efda991637166107fafe0c095b8f45b3bf651c620c096c:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_sqs-encryption-disabled-queue-server-side-encryption-disabled.yaml`](../../pocs/2025/2025_sqs-encryption-disabled-queue-server-side-encryption-disabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/sqs/sqs-encryption-disabled.yaml
- https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-configure-sse-existing-queue.html
- https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-configure-sqs-sse-queue.html
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/aws-policies/aws-general-policies/general-16-encrypt-sqs-queue
- https://medium.com/@leocherian/sqs-server-side-encryption-ae3fa70ad2c3
- https://hub.prowler.com/check/sqs_queues_server_side_encryption_enabled
- https://sourcery.ai/vulnerabilities/aws-sqs-encryption-missing
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/SQS/server-side-encryption.html
- https://docs.datadoghq.com/security/code_security/iac_security/iac_rules/terraform/aws/sqs_with_sse_disabled/
- http://docs.kics.io/2.1.9/queries/terraform-queries/aws/6e8849c1-3aa7-40e3-9063-b85ee300f29f/
- https://aws.amazon.com/blogs/compute/announcing-server-side-encryption-with-amazon-simple-queue-service-managed-encryption-keys-sse-sqs-by-default/
- https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-server-side-encryption.html
