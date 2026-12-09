---
title: 'firehose-server-side-encryption: Firehose Delivery Stream Server-Side Encryption - Disabled'
cve: ''
severity: 高危
type: ''
vendor: ''
product: firehose-server-side-encryption
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/firehose/firehose-server-side-encryption.yaml
biupoc_url: https://poc.biu.life/ti/vLZMkaCQcaXVqEHIFSH1EnnpELUGDIMOmVcHanvF8vsjcTOLfvjnGZzsknzK1ZRBpes8vbkG8uGm_5ePPn_iUzqr98LtqvIoR7rv73wPEf4LuFxgPmHGbQ40JNwz44Vm
references:
- https://docs.aws.amazon.com/firehose/latest/dev/encryption.html
- https://cloud-kb.sentinelone.com/migration/firehose-delivery-streams-encryption-disabled
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/aws-policies/aws-general-policies/ensure-aws-kinesis-firehoses-delivery-stream-is-encrypted
- https://repost.aws/questions/QUBJTiRa_JSkaBULafHvN_ag/enabling-sse-for-kinesis-firehose
- https://cloudanix.com/docs/aws/audit/dynamodbmonitoring/rules/firehose_delivery_stream_server_side_encryption
- https://github.com/aquasecurity/cloud-security-remediation-guides/blob/master/en/aws/firehose/firehose-delivery-streams-encrypted.md
- https://docs.aws.amazon.com/firehose/latest/APIReference/API_StartDeliveryStreamEncryption.html
- https://awscli.amazonaws.com/v2/documentation/api/2.0.34/reference/firehose/stop-delivery-stream-encryption.html
- https://stackoverflow.com/questions/53752246/kinesis-firehose-kms-encryption
- https://gsl.dome9.com/D9.AWS.CRY.103.html
- https://avd.aquasec.com/misconfig/aws/firehose/firehose-delivery-stream-destination-cmk-encrypted/
- https://stackzonecom.tawk.help/article/aws-config-rule-check-for-encryption-kinesis-firehose
- https://github.com/hashicorp/terraform-provider-aws/issues/6443
- https://docs.aws.amazon.com/config/latest/developerguide/kinesis-firehose-delivery-stream-encrypted.html
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.3
---

# firehose-server-side-encryption: Firehose Delivery Stream Server-Side Encryption - Disabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/vLZMkaCQcaXVqEHIFSH1EnnpELUGDIMOmVcHanvF8vsjcTOLfvjnGZzsknzK1ZRBpes8vbkG8uGm_5ePPn_iUzqr98LtqvIoR7rv73wPEf4LuFxgPmHGbQ40JNwz44Vm) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：firehose-server-side-encryption
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that your Amazon Kinesis Data Firehose delivery streams are encrypted using Server-Side Encryption.

## PoC

```yaml
id: firehose-server-side-encryption

info:
  name: Firehose Delivery Stream Server-Side Encryption - Disabled
  author: DhiyaneshDK
  severity: high
  description: |
    Ensure that your Amazon Kinesis Data Firehose delivery streams are encrypted using Server-Side Encryption.
  impact: |
    Disabling server-side encryption for Firehose delivery streams can result in unencrypted data being stored, exposing sensitive information to unauthorized access and increasing the risk of data breaches.
  remediation: |
    Enable server-side encryption for Firehose delivery streams to ensure that data is securely encrypted at rest, protecting sensitive information from unauthorized access.
  reference:
    - https://www.trendmicro.com/cloudoneconformity-staging/knowledge-base/aws/Firehose/delivery-stream-encrypted-with-kms-customer-master-keys.html
    - https://docs.aws.amazon.com/AmazonS3/latest/dev/UsingKMSEncryption.html
  tags: cloud,devops,aws,amazon,firehose,aws-cloud-config

variables:
  region: "us-west-2"

flow: |
  code(1)
  for(let DeliveryStreamNames of iterate(template.deliverys)){
    set("delivery", DeliveryStreamNames)
    code(2)
  }

self-contained: true

code:
  - engine:
      - sh
      - bash
    source: |
      aws firehose list-delivery-streams --region $region --query 'DeliveryStreamNames' --output json

    extractors:
      - type: json
        name: deliverys
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
        aws firehose describe-delivery-stream --region $region --delivery-stream-name $delivery --query 'DeliveryStreamDescription.DeliveryStreamEncryptionConfiguration.KeyType' --output json

    matchers:
      - type: word
        words:
          - "null"

    extractors:
      - type: dsl
        dsl:
          - '"Firehose delivery stream " + delivery + " is not encrypted using SSE"'
# digest: 4a0a00473045022100825ac43d6e8efea26cfe168b13e96f13a3740be4249fd74d052bb345993efc1702206bf26517661bb29b934396a24880567ee43a45cf3c91cc71a6e75bb08c2927ee:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_firehose-server-side-encryption-firehose-delivery-stream-server-side-encryption-disabled.yaml`](../../pocs/2025/2025_firehose-server-side-encryption-firehose-delivery-stream-server-side-encryption-disabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/firehose/firehose-server-side-encryption.yaml
- https://docs.aws.amazon.com/firehose/latest/dev/encryption.html
- https://cloud-kb.sentinelone.com/migration/firehose-delivery-streams-encryption-disabled
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/aws-policies/aws-general-policies/ensure-aws-kinesis-firehoses-delivery-stream-is-encrypted
- https://repost.aws/questions/QUBJTiRa_JSkaBULafHvN_ag/enabling-sse-for-kinesis-firehose
- https://cloudanix.com/docs/aws/audit/dynamodbmonitoring/rules/firehose_delivery_stream_server_side_encryption
- https://github.com/aquasecurity/cloud-security-remediation-guides/blob/master/en/aws/firehose/firehose-delivery-streams-encrypted.md
- https://docs.aws.amazon.com/firehose/latest/APIReference/API_StartDeliveryStreamEncryption.html
- https://awscli.amazonaws.com/v2/documentation/api/2.0.34/reference/firehose/stop-delivery-stream-encryption.html
- https://stackoverflow.com/questions/53752246/kinesis-firehose-kms-encryption
- https://gsl.dome9.com/D9.AWS.CRY.103.html
- https://avd.aquasec.com/misconfig/aws/firehose/firehose-delivery-stream-destination-cmk-encrypted/
- https://stackzonecom.tawk.help/article/aws-config-rule-check-for-encryption-kinesis-firehose
- https://github.com/hashicorp/terraform-provider-aws/issues/6443
- https://docs.aws.amazon.com/config/latest/developerguide/kinesis-firehose-delivery-stream-encrypted.html
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.3
