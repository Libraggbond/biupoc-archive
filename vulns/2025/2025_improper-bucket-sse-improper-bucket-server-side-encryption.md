---
title: 'improper-bucket-sse: Improper Bucket Server-Side Encryption'
cve: ''
severity: 中危
type: ''
vendor: ''
product: improper-bucket-sse
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/alibaba/oss/improper-bucket-sse.yaml
biupoc_url: https://poc.biu.life/ti/XwswY87cbG2gXneTku8UF6oyT2BvEtZ2VpTk4ArEI5twSjJfmZWPpp58obliVesfW4oLlaXYQyzNQx0qfEAl8sRL1OWQd-iHXw
references:
- https://github.com/projectdiscovery/nuclei-templates
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.1
- https://github.com/projectdiscovery/nuclei-templates/releases
---

# improper-bucket-sse: Improper Bucket Server-Side Encryption

> 数据来源：[BiuPoC](https://poc.biu.life/ti/XwswY87cbG2gXneTku8UF6oyT2BvEtZ2VpTk4ArEI5twSjJfmZWPpp58obliVesfW4oLlaXYQyzNQx0qfEAl8sRL1OWQd-iHXw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：improper-bucket-sse
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Determine the Server-Side Encryption (SSE) feature configuration available for the selected OSS bucket. For compliance, the SSEAlgorithm must be set to KMS.

## PoC

```yaml
id: improper-bucket-sse

info:
  name: Improper Bucket Server-Side Encryption
  author: ritikchaddha
  severity: medium
  description: |
    Determine the Server-Side Encryption (SSE) feature configuration available for the selected OSS bucket. For compliance, the SSEAlgorithm must be set to KMS.
  reference:
    - https://www.trendmicro.com/cloudoneconformity/knowledge-base/alibaba-cloud/AlibabaCloud-OSS/enable-sse-with-customer-managed-key.html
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

    matchers:
      - type: regex
        regex:
          - 'SSEAlgorithm:\s?AES256'
          - 'StatusCode=404'

    extractors:
      - type: dsl
        dsl:
          - 'bucket + " Bucket SSEAlgorithm is not set to KMS"'
# digest: 490a0046304402205bdf1095c23f74d8032d8c8ed10841cd2574f186f2d0a7e6a8b484974f0079c30220378a0a9868705810364cd850515e1f5a63b7596aef948a1a65372871462b69a6:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_improper-bucket-sse-improper-bucket-server-side-encryption.yaml`](../../pocs/2025/2025_improper-bucket-sse-improper-bucket-server-side-encryption.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/alibaba/oss/improper-bucket-sse.yaml
- https://github.com/projectdiscovery/nuclei-templates
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.1
- https://github.com/projectdiscovery/nuclei-templates/releases
