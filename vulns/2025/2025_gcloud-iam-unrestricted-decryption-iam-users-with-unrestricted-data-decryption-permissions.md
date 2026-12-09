---
title: 'gcloud-iam-unrestricted-decryption: IAM Users with Unrestricted Data Decryption Permissions'
cve: ''
severity: 中危
type: ''
vendor: ''
product: gcloud-iam
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/iam/gcloud-iam-unrestricted-decryption.yaml
biupoc_url: https://poc.biu.life/ti/trnIiiqELrqy7SCciOg8XMNMPAAl_j3zlZAScBFdJtijOXLZzV-oSWk4qW_iwQrkC6Rg9LDj2nL0OKaVJc9nBKnevE6Zl4il35LUU5WmTy6vmmLB6XCCpOQB_cyNOBsseWA
references:
- https://docs.cloud.google.com/kms/docs/iam
- https://oneuptime.com/blog/post/2026-02-17-how-to-grant-granular-encrypt-decrypt-permissions-on-specific-cloud-kms-keys-in-gcp/view
- https://nuclei-templates.com/vulnerability/dast/
- https://docs.cloud.google.com/iam/docs/using-iam-securely
- https://rhinosecuritylabs.com/gcp/iam-privilege-escalation-gcp-cloudbuild/
---

# gcloud-iam-unrestricted-decryption: IAM Users with Unrestricted Data Decryption Permissions

> 数据来源：[BiuPoC](https://poc.biu.life/ti/trnIiiqELrqy7SCciOg8XMNMPAAl_j3zlZAScBFdJtijOXLZzV-oSWk4qW_iwQrkC6Rg9LDj2nL0OKaVJc9nBKnevE6Zl4il35LUU5WmTy6vmmLB6XCCpOQB_cyNOBsseWA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：gcloud-iam
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that IAM users with data decryption permissions should use conditions to enforce strict controls, enhancing data protection and reducing risks of unauthorized decryption. For compliance, the Cloud KMS CryptoKey Decrypter (roles/cloudkms.cryptoKeyDecrypter), Cloud KMS Crypto Operator (roles/cloudkms.cryptoOperator), and Cloud KMS CryptoKey Encrypter/Decrypter (roles/cloudkms.cryptoKeyEncrypterDecrypter) roles must have a condition preventing data decryption with any KMS key.

## PoC

```yaml
id: gcloud-iam-unrestricted-decryption

info:
  name: IAM Users with Unrestricted Data Decryption Permissions
  author: princechaddha
  severity: medium
  description: |
    Ensure that IAM users with data decryption permissions should use conditions to enforce strict controls, enhancing data protection and reducing risks of unauthorized decryption. For compliance, the Cloud KMS CryptoKey Decrypter (roles/cloudkms.cryptoKeyDecrypter), Cloud KMS Crypto Operator (roles/cloudkms.cryptoOperator), and Cloud KMS CryptoKey Encrypter/Decrypter (roles/cloudkms.cryptoKeyEncrypterDecrypter) roles must have a condition preventing data decryption with any KMS key.
  impact: |
    Without conditions on decryption permissions, IAM users can decrypt data using any KMS key in the project, potentially leading to unauthorized access to sensitive data.
  remediation: |
    Add IAM conditions to roles that allow decryption operations, restricting access to specific KMS keys. This can be done using resource.type and resource.name conditions in the IAM policy.
  reference:
    - https://www.trendmicro.com/cloudoneconformity/knowledge-base/gcp/IAM/decryption-with-all-keys-not-allowed.html
    - https://cloud.google.com/kms/docs/reference/permissions-and-roles
  tags: cloud,devops,gcp,gcloud,iam,security,encryption,kms,gcp-cloud-config

flow: |
  code(1)
  for(let projectId of iterate(template.projectIds)){
    set("projectId", projectId)
    code(2)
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
      gcloud projects get-iam-policy $projectId --format="json(bindings[?(@.role=='roles/cloudkms.cryptoKeyDecrypter' || @.role=='roles/cloudkms.cryptoOperator' || @.role=='roles/cloudkms.cryptoKeyEncrypterDecrypter')])"

    matchers:
      - type: word
        words:
          - '"condition":'
        negative: true

    extractors:
      - type: dsl
        dsl:
          - '"Project " + projectId + " has IAM users with unrestricted decryption permissions that can access all KMS keys"'
# digest: 490a00463044022012b07c04fff07c91b88ee8cd99e7411c0e7d79981f997ef24f1673f40235e490022055de031c4e4baf88803b9dbe0bc30fe24c5edbf8c3d04fe0f8ff3bce3b68316e:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-iam-unrestricted-decryption-iam-users-with-unrestricted-data-decryption-permissions.yaml`](../../pocs/2025/2025_gcloud-iam-unrestricted-decryption-iam-users-with-unrestricted-data-decryption-permissions.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/iam/gcloud-iam-unrestricted-decryption.yaml
- https://docs.cloud.google.com/kms/docs/iam
- https://oneuptime.com/blog/post/2026-02-17-how-to-grant-granular-encrypt-decrypt-permissions-on-specific-cloud-kms-keys-in-gcp/view
- https://nuclei-templates.com/vulnerability/dast/
- https://docs.cloud.google.com/iam/docs/using-iam-securely
- https://rhinosecuritylabs.com/gcp/iam-privilege-escalation-gcp-cloudbuild/
