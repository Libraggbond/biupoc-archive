---
title: 'sse-cmk-disabled: Server-Side Encryption with Customer Managed Key - Disabled'
cve: ''
severity: 高危
type: ''
vendor: ''
product: sse-cmk-disabled
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/alibaba/oss/sse-cmk-disabled.yaml
biupoc_url: https://poc.biu.life/ti/xoZ7vCCDuS6o1PyByGs9iQEOol_0Onxzowf5zw3GQ2Q6BjZvELufPWRB6e9GWmIiGJdN3dy6mRr8IE9F2P636Hq1xENtQTg2MDrWewWA9khYZBUCufQ8TPQRyZthCUIY
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.1
- https://github.com/projectdiscovery/nuclei-templates
---

# sse-cmk-disabled: Server-Side Encryption with Customer Managed Key - Disabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/xoZ7vCCDuS6o1PyByGs9iQEOol_0Onxzowf5zw3GQ2Q6BjZvELufPWRB6e9GWmIiGJdN3dy6mRr8IE9F2P636Hq1xENtQTg2MDrWewWA9khYZBUCufQ8TPQRyZthCUIY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：sse-cmk-disabled
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that Server-Side Encryption (SSE) is using customer-managed keys (CMKs) instead of service-managed keys to protect your OSS data at rest. SSE with customer-managed keys (also known as Bring Your Own Key - BYOK) enables you to have full control over the encryption and decryption process and meet strict compliance requirements.

## PoC

```yaml
id: sse-cmk-disabled

info:
  name: Server-Side Encryption with Customer Managed Key - Disabled
  author: ritikchaddha
  severity: high
  description: |
    Ensure that Server-Side Encryption (SSE) is using customer-managed keys (CMKs) instead of service-managed keys to protect your OSS data at rest. SSE with customer-managed keys (also known as Bring Your Own Key - BYOK) enables you to have full control over the encryption and decryption process and meet strict compliance requirements.
  reference:
    - https://www.trendmicro.com/cloudoneconformity/knowledge-base/alibaba-cloud/AlibabaCloud-OSS/enable-sse-with-customer-managed-key.html
  metadata:
    max-request: 1
    verified: true
  tags: cloud,devops,aliyun,alibaba,aliyun-cloud-config,ecs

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
      ossutil bucket-encryption --method get $bucket --RegionId $region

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
      aliyun kms DescribeKey --KeyId $KmsID --RegionId $region

    matchers-condition: and
    matchers:
      - type: word
        words:
          - 'Creator": "Rds'

    extractors:
      - type: dsl
        dsl:
          - 'KmsID + " SSE with customer-managed keys Disable"'
# digest: 4b0a00483046022100b066e8817becee38cb2b4857e6b84c939bb4cc9db6dae5efa90543d3c1becd57022100ecf71b3ad8d9d15f7eecc8f24441926de5d67b184ca58119e77fb12add36bfe2:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_sse-cmk-disabled-server-side-encryption-with-customer-managed-key-disabled.yaml`](../../pocs/2025/2025_sse-cmk-disabled-server-side-encryption-with-customer-managed-key-disabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/alibaba/oss/sse-cmk-disabled.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.1
- https://github.com/projectdiscovery/nuclei-templates
