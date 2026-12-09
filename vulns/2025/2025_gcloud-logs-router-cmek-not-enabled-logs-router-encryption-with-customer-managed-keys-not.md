---
title: 'gcloud-logs-router-cmek-not-enabled: Logs Router Encryption with Customer-Managed Keys Not Enabled'
cve: ''
severity: 高危
type: ''
vendor: ''
product: gcloud logs router cmek not enabled
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/logging/gcloud-logs-router-cmek-not-enabled.yaml
biupoc_url: https://poc.biu.life/ti/9fgX3rjo84MDMZ0EAirB2nUZg9A7DSIVYmNyWUG55i3c02F_RIJ2RWvL7Yn3gj3fyAEltI1IBhenqCCBcqhfi8qgjTLTU8EDtXwP8avn3rUBsTCqgNlicMwOgBfxg3BxFYxICooMLmFkwPoTpg
references:
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/CloudLogging/enable-encryption-with-cmks-for-logs-router.html
- https://docs.cloud.google.com/logging/docs/routing/managed-encryption
- https://www.binadox.com/blog/binadox-article-enable-encryption-with-cmks-for-logs-router/
- https://cloud-kb.sentinelone.com/log-encryption-disabled
- https://docs.cloud.google.com/logging/docs/routing/managed-encryption-storage
- https://docs.cloud.google.com/logging/docs/routing/troubleshoot-cmek-orgs
---

# gcloud-logs-router-cmek-not-enabled: Logs Router Encryption with Customer-Managed Keys Not Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/9fgX3rjo84MDMZ0EAirB2nUZg9A7DSIVYmNyWUG55i3c02F_RIJ2RWvL7Yn3gj3fyAEltI1IBhenqCCBcqhfi8qgjTLTU8EDtXwP8avn3rUBsTCqgNlicMwOgBfxg3BxFYxICooMLmFkwPoTpg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：gcloud logs router cmek not enabled
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that Google Cloud Logs Router data is encrypted with Customer-Managed Keys (CMKs) to provide full control over your data encryption and decryption process and to help meet compliance requirements. Using Cloud Key Management Service (Cloud KMS), you can create and manage your CMKs, ensuring secure and efficient encryption key management, controlled key rotation, and revocation mechanisms.

## PoC

```yaml
id: gcloud-logs-router-cmek-not-enabled

info:
  name: Logs Router Encryption with Customer-Managed Keys Not Enabled
  author: princechaddha
  severity: high
  description: |
    Ensure that Google Cloud Logs Router data is encrypted with Customer-Managed Keys (CMKs) to provide full control over your data encryption and decryption process and to help meet compliance requirements. Using Cloud Key Management Service (Cloud KMS), you can create and manage your CMKs, ensuring secure and efficient encryption key management, controlled key rotation, and revocation mechanisms.
  impact: |
    Without Customer-Managed Keys (CMKs) encryption, your Logs Router data may not meet organizational compliance requirements and is not protected by keys you control, potentially exposing sensitive information to unauthorized access.
  remediation: |
    Enable Customer-Managed Keys (CMKs) for Logs Router encryption within your GCP organization by configuring Cloud KMS keys and associating them with the Logs Router service. Ensure the CMKs are properly managed and rotated per compliance requirements.
  reference:
    - https://cloud.google.com/logging/docs/routing/managed-encryption
  tags: cloud,devops,gcp,gcloud,google-cloud-logging,gcp-cloud-config

self-contained: true

code:
  - engine:
      - sh
      - bash
    source: |
      gcloud alpha logging cmek-settings describe --organization=$organization --format="json(kmsKeyName)"

    matchers:
      - type: word
        words:
          - 'null'

    extractors:
      - type: dsl
        dsl:
          - '"Logs Router Encryption with CMK not enabled for your organization"'
# digest: 4b0a00483046022100a94c7e2231181d06405b8fb53b9603a32c3d7db83381ad64935458a6c6e6d92a022100f787d993f5a41dc335e362a5b2b88fec08577e5bb41b6b83b64e5c91ba323972:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-logs-router-cmek-not-enabled-logs-router-encryption-with-customer-managed-keys-not.yaml`](../../pocs/2025/2025_gcloud-logs-router-cmek-not-enabled-logs-router-encryption-with-customer-managed-keys-not.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/logging/gcloud-logs-router-cmek-not-enabled.yaml
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/CloudLogging/enable-encryption-with-cmks-for-logs-router.html
- https://docs.cloud.google.com/logging/docs/routing/managed-encryption
- https://www.binadox.com/blog/binadox-article-enable-encryption-with-cmks-for-logs-router/
- https://cloud-kb.sentinelone.com/log-encryption-disabled
- https://docs.cloud.google.com/logging/docs/routing/managed-encryption-storage
- https://docs.cloud.google.com/logging/docs/routing/troubleshoot-cmek-orgs
