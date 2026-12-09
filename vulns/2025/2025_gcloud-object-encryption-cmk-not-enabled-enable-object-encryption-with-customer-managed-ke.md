---
title: 'gcloud-object-encryption-cmk-not-enabled: Enable Object Encryption with Customer-Managed Keys for Cloud Storage Buckets'
cve: ''
severity: 高危
type: ''
vendor: ''
product: gcloud
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/storage/gcloud-object-encryption-cmk-not-enabled.yaml
biupoc_url: https://poc.biu.life/ti/_l9GLREzvMd3VC3Y8muToLW1iMG-fGN1yRQPxP4YdPCNatui3XeN6WaTFvXAjdKN8efTBbTvCOsZmas7UZQ2xy-oor_3GHs7vOkIWRtQ0h3Cgm0W_J51j2tQS-dCNkPKgIoNPPBTD6kG3EuZMsygkGW06YLSYc7TJq4
references:
- https://cve.imfht.com/poc_detail/018a8348a8fe5d671cc55ccc3616be2152bbdc85
- https://docs.cloud.google.com/storage/docs/encryption/using-customer-managed-keys
- https://docs.cloud.google.com/storage/docs/encryption/customer-managed-keys
- https://oneuptime.com/blog/post/2026-02-17-how-to-implement-server-side-encryption-with-customer-managed-keys-in-google-cloud-storage/view
- https://www.youtube.com/watch?v=-gEaUdzE25M
---

# gcloud-object-encryption-cmk-not-enabled: Enable Object Encryption with Customer-Managed Keys for Cloud Storage Buckets

> 数据来源：[BiuPoC](https://poc.biu.life/ti/_l9GLREzvMd3VC3Y8muToLW1iMG-fGN1yRQPxP4YdPCNatui3XeN6WaTFvXAjdKN8efTBbTvCOsZmas7UZQ2xy-oor_3GHs7vOkIWRtQ0h3Cgm0W_J51j2tQS-dCNkPKgIoNPPBTD6kG3EuZMsygkGW06YLSYc7TJq4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：gcloud
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that your Google Cloud Storage data is encrypted at rest using Customer-Managed Keys (CMKs) to maintain full control over your data encryption and decryption processes. CMKs can be managed with the Cloud Key Management Service (Cloud KMS).

## PoC

```yaml
id: gcloud-object-encryption-cmk-not-enabled

info:
  name: Enable Object Encryption with Customer-Managed Keys for Cloud Storage Buckets
  author: princechaddha
  severity: high
  description: |
    Ensure that your Google Cloud Storage data is encrypted at rest using Customer-Managed Keys (CMKs) to maintain full control over your data encryption and decryption processes. CMKs can be managed with the Cloud Key Management Service (Cloud KMS).
  impact: |
    Without CMK encryption, you lose the ability to manage key rotation, encryption policies, and data access, potentially exposing sensitive data to unauthorized access.
  remediation: |
    Configure your Cloud Storage buckets to use Customer-Managed Keys (CMKs) for encryption to enhance data security and comply with organizational policies.
  reference:
    - https://cloud.google.com/storage/docs/encryption/customer-managed-keys
  tags: cloud,devops,gcp,gcloud,google-cloud-storage,encryption,cmk,security,gcp-cloud-config

flow: |
  code(1)
  for(let projectId of iterate(template.projectIds)){
    set("projectId", projectId)
    code(2)
    for(let bucketName of iterate(template.buckets)){
      set("bucketName", bucketName)
      code(3)
    }
  }

self-contained: true

code:
  - engine:
      - sh
      - bash
    source: |
      gcloud projects list --format="json(projectId)"

    extractors:
      - type: json
        name: projectIds
        internal: true
        json:
          - '.[].projectId'

  - engine:
      - sh
      - bash
    source: |
      gsutil ls -p $projectId | jq -R . | jq -s .

    extractors:
      - type: json
        name: buckets
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
      gsutil kms encryption $bucketName

    matchers:
      - type: word
        part: body
        words:
          - "no default encryption key"

    extractors:
      - type: dsl
        dsl:
          - '"The bucket " + bucketName + " in project " + projectId + " is not encrypted using a Customer-Managed Key (CMK)."'
# digest: 4b0a00483046022100f2b251272464706d2ebe21caf15af113e930e0aeb02848e4f5d025750611883a022100d083dc3e0b9fb9b18964130a1468af82e0d35a8bc873e7ee13fa3dc8f5025569:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-object-encryption-cmk-not-enabled-enable-object-encryption-with-customer-managed-ke.yaml`](../../pocs/2025/2025_gcloud-object-encryption-cmk-not-enabled-enable-object-encryption-with-customer-managed-ke.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/storage/gcloud-object-encryption-cmk-not-enabled.yaml
- https://cve.imfht.com/poc_detail/018a8348a8fe5d671cc55ccc3616be2152bbdc85
- https://docs.cloud.google.com/storage/docs/encryption/using-customer-managed-keys
- https://docs.cloud.google.com/storage/docs/encryption/customer-managed-keys
- https://oneuptime.com/blog/post/2026-02-17-how-to-implement-server-side-encryption-with-customer-managed-keys-in-google-cloud-storage/view
- https://www.youtube.com/watch?v=-gEaUdzE25M
