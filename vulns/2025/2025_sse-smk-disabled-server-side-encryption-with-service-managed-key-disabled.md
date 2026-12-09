---
title: 'sse-smk-disabled: Server-Side Encryption with Service Managed Key - Disabled'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Server-Side Encryption with Service Managed Key - Disabled
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/alibaba/oss/sse-smk-disabled.yaml
biupoc_url: https://poc.biu.life/ti/kCvIs1PNQQpnvvHOYewOXndkzMYj-0kBZoX9ZJV2g2S1fORSRbzHSxvS1r78P-NoTCV73naoO3LDvhNHhTr_L55fXZKLgXKu2kv35EYTCxVa25C_-MNr7M0XsZs
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.1
- https://github.com/projectdiscovery/nuclei-templates
---

# sse-smk-disabled: Server-Side Encryption with Service Managed Key - Disabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/kCvIs1PNQQpnvvHOYewOXndkzMYj-0kBZoX9ZJV2g2S1fORSRbzHSxvS1r78P-NoTCV73naoO3LDvhNHhTr_L55fXZKLgXKu2kv35EYTCxVa25C_-MNr7M0XsZs) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Server-Side Encryption with Service Managed Key - Disabled
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that Server-Side Encryption (SSE) is using customer-managed keys (CMKs) instead of service-managed keys to protect your OSS data at rest. SSE with customer-managed keys (also known as Bring Your Own Key - BYOK) enables you to have full control over the encryption and decryption process and meet strict compliance requirements.

## PoC

```yaml
id: sse-smk-disabled

info:
  name: Server-Side Encryption with Service Managed Key - Disabled
  author: ritikchaddha
  severity: high
  description: |
    Ensure that Server-Side Encryption (SSE) is using customer-managed keys (CMKs) instead of service-managed keys to protect your OSS data at rest. SSE with customer-managed keys (also known as Bring Your Own Key - BYOK) enables you to have full control over the encryption and decryption process and meet strict compliance requirements.
  reference:
    - https://www.trendmicro.com/cloudoneconformity/knowledge-base/alibaba-cloud/AlibabaCloud-OSS/enable-sse-with-service-key.html
  metadata:
    max-request: 1
    verified: true
  tags: cloud,devops,aliyun,alibaba,aliyun-cloud-config,oss

variables:
  region: "cn-hangzhou"

flow: |
  code(1)
  for (let BucketName of iterate(template.bucketname)) {
    set("bucket", BucketName)
    code(2)
    for (let KMSMasterKeyID of iterate(template.KmsID)) {
      set("KmsID", KMSMasterKeyID)
      code(3)
    }
  }

self-contained: true

code:
  - engine:
      - sh
      - bash
    source: |
      ossutil ls -s --region $region

    extractors:
      - type: regex
        name: bucketname
        internal: true
        regex:
          - 'oss://([a-zA-Z0-9-]+)'

  - engine:
      - sh
      - bash
    source: |
      ossutil bucket-encryption --method get $bucket

    extractors:
      - type: regex
        name: KmsID
        internal: true
        regex:
          - 'KMSMasterKeyID: ([a-z0-9-]+)'

  - engine:
      - sh
      - bash

    source: |
      aliyun kms ListAliasesByKeyId --KeyId $KmsID

    matchers:
      - type: word
        words:
          - 'AliasName": "alias/acs/rds'

    extractors:
      - type: dsl
        dsl:
          - 'KmsID + " SSE with service-managed key Disable"'
# digest: 490a0046304402201f11561ccac93c5f9c3f01b039ab732fcda5bd2fbea367d3f69e40a2116e2e9d022072c6621d2ee39c602af009b2127eaf59b7fbb7d03a39843c98636bcdd61592b6:41987585204b393149694b2205534b1a
```

独立文件：[`pocs/2025/2025_sse-smk-disabled-server-side-encryption-with-service-managed-key-disabled.yaml`](../../pocs/2025/2025_sse-smk-disabled-server-side-encryption-with-service-managed-key-disabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/alibaba/oss/sse-smk-disabled.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.1
- https://github.com/projectdiscovery/nuclei-templates
