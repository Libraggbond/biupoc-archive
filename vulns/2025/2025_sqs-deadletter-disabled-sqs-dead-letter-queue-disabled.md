---
title: 'sqs-deadletter-disabled: SQS Dead Letter Queue - Disabled'
cve: ''
severity: 中危
type: ''
vendor: ''
product: SQS
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/sqs/sqs-deadletter-disabled.yaml
biupoc_url: https://poc.biu.life/ti/-9Hz6e8FChSExRvBTEHKNbCOvJ2H-SaLD5TD_Di_d-0Gnc1N95T_vSRofaGpj8oOlKRJDXO2_A9hRLFVxNI2wR9yMpsXHfQ
references:
- https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-dead-letter-queues.html
- https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-configure-dead-letter-queue.html
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.1
- https://repost.aws/questions/QU6S7Kzhe4T3yWAQbyuHufow/regarding-sqs-dead-letter-queue-dlq
- https://ranthebuilder.cloud/blog/amazon-sqs-dead-letter-queues-and-failures-handling-best-practices/
- https://stackoverflow.com/questions/75113932/in-aws-sqs-the-start-dlq-redrive-button-is-disabled
- https://repost.aws/knowledge-center/sqs-dead-letter-queue
- https://cloud-kb.sentinelone.com/sqs-missing-dead-letter-queue
---

# sqs-deadletter-disabled: SQS Dead Letter Queue - Disabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/-9Hz6e8FChSExRvBTEHKNbCOvJ2H-SaLD5TD_Di_d-0Gnc1N95T_vSRofaGpj8oOlKRJDXO2_A9hRLFVxNI2wR9yMpsXHfQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：SQS
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Identify any publicly accessible Amazon SQS queues and update their permissions in order to protect against unauthorized users.

## PoC

```yaml
id: sqs-deadletter-disabled

info:
  name: SQS Dead Letter Queue - Disabled
  author: DhiyaneshDK
  severity: medium
  description: |
    Identify any publicly accessible Amazon SQS queues and update their permissions in order to protect against unauthorized users.
  impact: |
    Disabling SQS Dead Letter Queue can lead to message loss or processing failures going unnoticed, impacting application reliability and error handling.
  remediation: |
    Enable and configure a Dead Letter Queue (DLQ) to capture and isolate undelivered messages for troubleshooting and retries.
  reference:
    - https://www.trendmicro.com/cloudoneconformity-staging/knowledge-base/aws/SQS/dead-letter-queue.html
    - https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-dead-letter-queues.html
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
        aws sqs get-queue-attributes --region $region --queue-url $queueurl --attribute-names RedrivePolicy --query 'Attributes.RedrivePolicy' --output json

    matchers:
      - type: word
        words:
          - 'null'

    extractors:
      - type: dsl
        dsl:
          - '"SQS Dead Letter Queue " + queueurl + " is Disabled"'
# digest: 490a0046304402207e07ef8457577d7d2b255b53699794d8c141cebf5eac23f99bb82c02ad3b6f7202201f457f4174ef3e3fb16a99ba6046aaceca0c2cfd648e64e6e952238f4453fbd6:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_sqs-deadletter-disabled-sqs-dead-letter-queue-disabled.yaml`](../../pocs/2025/2025_sqs-deadletter-disabled-sqs-dead-letter-queue-disabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/sqs/sqs-deadletter-disabled.yaml
- https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-dead-letter-queues.html
- https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-configure-dead-letter-queue.html
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.1
- https://repost.aws/questions/QU6S7Kzhe4T3yWAQbyuHufow/regarding-sqs-dead-letter-queue-dlq
- https://ranthebuilder.cloud/blog/amazon-sqs-dead-letter-queues-and-failures-handling-best-practices/
- https://stackoverflow.com/questions/75113932/in-aws-sqs-the-start-dlq-redrive-button-is-disabled
- https://repost.aws/knowledge-center/sqs-dead-letter-queue
- https://cloud-kb.sentinelone.com/sqs-missing-dead-letter-queue
