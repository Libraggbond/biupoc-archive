---
title: 'firehose-server-destination-encryption: Firehose Delivery Stream Destination Encryption - Disabled'
cve: ''
severity: 中危
type: ''
vendor: ''
product: firehose-server-destination-encryption
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/firehose/firehose-server-destination-encryption.yaml
biupoc_url: https://poc.biu.life/ti/c101jLwyEVNT3ko5jrjmxFPoAVp-pHqv-ft_toroPtJwbHHrP_DsTGOhaTd9bKWWfOoOlZIbfCo7HLKOXfTtAEEE82z5Ir_bTBSDk_4x0hc3tO6mhf_fRQfNVQoV7BdND4k
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.3
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/firehose/firehose-server-destination-encryption.yaml
- https://docs.aws.amazon.com/firehose/latest/dev/encryption.html
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/Firehose/delivery-stream-destination-encryption.html
- https://cloud-kb.sentinelone.com/migration/firehose-delivery-streams-encryption-disabled
- https://github.com/aquasecurity/cloud-security-remediation-guides/blob/master/en/aws/firehose/firehose-delivery-streams-encrypted.md
---

# firehose-server-destination-encryption: Firehose Delivery Stream Destination Encryption - Disabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/c101jLwyEVNT3ko5jrjmxFPoAVp-pHqv-ft_toroPtJwbHHrP_DsTGOhaTd9bKWWfOoOlZIbfCo7HLKOXfTtAEEE82z5Ir_bTBSDk_4x0hc3tO6mhf_fRQfNVQoV7BdND4k) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：firehose-server-destination-encryption
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that your Kinesis Firehose delivery stream data records are encrypted at destination (i.e. Amazon S3) in order to meet regulatory requirements and protect your Firehose data at rest.

## PoC

```yaml
id: firehose-server-destination-encryption

info:
  name: Firehose Delivery Stream Destination Encryption - Disabled
  author: DhiyaneshDK
  severity: medium
  description: |
    Ensure that your Kinesis Firehose delivery stream data records are encrypted at destination (i.e. Amazon S3) in order to meet regulatory requirements and protect your Firehose data at rest.
  impact: |
    Disabling encryption for Firehose delivery stream destinations can lead to sensitive data being stored unencrypted, increasing the risk of data exposure and unauthorized access.
  remediation: |
    Enable encryption for Firehose delivery stream destinations to ensure that all data is encrypted at rest, safeguarding sensitive information from unauthorized access and potential data breaches.
  reference:
    - https://www.trendmicro.com/cloudoneconformity-staging/knowledge-base/aws/Firehose/delivery-stream-destination-encryption.html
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
        aws firehose describe-delivery-stream --region $region --delivery-stream-name $delivery --query 'DeliveryStreamDescription.Destinations[*].ExtendedS3DestinationDescription.EncryptionConfiguration' --output json

    matchers:
      - type: word
        words:
          - "NoEncryption"

    extractors:
      - type: dsl
        dsl:
          - '"Firehose Delivery Stream Destination " + delivery + " Encryption is Disabled"'
# digest: 4a0a00473045022100ffd599cc03999ee32dc74725353120df19ea1200318f380ede42d30cb410ddb6022017ea31b05fa2066146fa33cca3d6e4304f106dd0db9141381e0bb98c017b9c68:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_firehose-server-destination-encryption-firehose-delivery-stream-destination-encryption-dis.yaml`](../../pocs/2025/2025_firehose-server-destination-encryption-firehose-delivery-stream-destination-encryption-dis.yaml)


## 参考链接

- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.3
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/aws/firehose/firehose-server-destination-encryption.yaml
- https://docs.aws.amazon.com/firehose/latest/dev/encryption.html
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/aws/Firehose/delivery-stream-destination-encryption.html
- https://cloud-kb.sentinelone.com/migration/firehose-delivery-streams-encryption-disabled
- https://github.com/aquasecurity/cloud-security-remediation-guides/blob/master/en/aws/firehose/firehose-delivery-streams-encrypted.md
