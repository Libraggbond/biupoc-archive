---
title: 'gcloud-service-account-user-keys: User-Managed Service Account Keys Found'
cve: ''
severity: 中危
type: ''
vendor: ''
product: gcloud-service-account-user-keys
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/iam/gcloud-service-account-user-keys.yaml
biupoc_url: https://poc.biu.life/ti/VnqbT9V6DS8prIHXb1w6KzxHkRPCJZHaNkfmdxXDKROYRpgkc1Pf7rjGdnBn2c1aj1TSbv3gJ52aPpmlUFjlxOF_brR6K5I_Ki1IjU1gx99Ywss
references:
- https://docs.cloud.google.com/iam/docs/keys-list-get
- https://docs.cloud.google.com/iam/docs/keys-create-delete
- https://cloud.google.com/blog/products/identity-security/help-keep-your-google-cloud-service-account-keys-safe
- https://docs.datadoghq.com/security/default_rules/def-000-2rk/
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/CloudIAM/rotate-service-account-user-managed-keys.html
- https://cloud.google.com/blog/products/identity-security/three-services-to-investigate-gcp-service-account-usage
- https://www.sohamkamani.com/cloud/gcp-authentication/
- https://stackoverflow.com/questions/59966620/how-do-i-get-public-key-of-a-user-managed-service-account-in-google-cloud-platfo
- https://stackoverflow.com/questions/66135018/how-to-distinguish-system-managed-key-and-customer-managed-key-in-google-cloud-p
- https://jryancanty.medium.com/stop-downloading-google-cloud-service-account-keys-1811d44a97d9
---

# gcloud-service-account-user-keys: User-Managed Service Account Keys Found

> 数据来源：[BiuPoC](https://poc.biu.life/ti/VnqbT9V6DS8prIHXb1w6KzxHkRPCJZHaNkfmdxXDKROYRpgkc1Pf7rjGdnBn2c1aj1TSbv3gJ52aPpmlUFjlxOF_brR6K5I_Ki1IjU1gx99Ywss) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：gcloud-service-account-user-keys
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that your Google Cloud Platform (GCP) user-managed service accounts are using GCP-managed keys instead of user-managed keys for authentication. For user-managed key pairs, key management operations such as key storage, key distribution, key revocation, key recovery, and key rotation, as well as key protection against unauthorized access, are your responsibilities.

## PoC

```yaml
id: gcloud-service-account-user-keys

info:
  name: User-Managed Service Account Keys Found
  author: princechaddha
  severity: medium
  description: |
    Ensure that your Google Cloud Platform (GCP) user-managed service accounts are using GCP-managed keys instead of user-managed keys for authentication. For user-managed key pairs, key management operations such as key storage, key distribution, key revocation, key recovery, and key rotation, as well as key protection against unauthorized access, are your responsibilities.
  impact: |
    Using user-managed keys can lead to potential security risks such as unauthorized access if keys are not properly managed and secured.
  remediation: |
    Transition to using GCP-managed keys for service accounts to ensure key management is handled by Google Cloud, thereby enhancing security and reducing the administrative burden of manual key management.
  reference:
    - https://cloud.google.com/iam/docs/managing-service-account-keys
  tags: cloud,devops,gcp,gcloud,google-cloud-iam,gcp-cloud-config

flow: |
  code(1)
  for(let projectId of iterate(template.projectIds)){
    set("projectId", projectId)
    code(2)
    for(let email of iterate(template.emails)){
      set("email", email)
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
          - ".[].projectId"

  - engine:
      - sh
      - bash
    source: |
      gcloud iam service-accounts list --project $projectId --format="json(email)"

    extractors:
      - type: json
        name: emails
        internal: true
        json:
          - ".[].email"

  - engine:
      - sh
      - bash
    source: |
      gcloud iam service-accounts keys list --iam-account=$email --managed-by=user --format="json"

    matchers:
      - type: word
        words:
          - "USER_MANAGED"
          - "KEY_ID"
        condition: or

    extractors:
      - type: dsl
        dsl:
          - '"User-Managed Keys Found in Service Account " + email + " in project " + projectId'
# digest: 490a0046304402200b5e24605932c74af12b6c325e37ca631802cc31f53ffbd0bc812862c1f2a6bf02205f1402f6334cba1c99ea9385c89646f8a707b752850f350c30263061779818c3:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-service-account-user-keys-user-managed-service-account-keys-found.yaml`](../../pocs/2025/2025_gcloud-service-account-user-keys-user-managed-service-account-keys-found.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/iam/gcloud-service-account-user-keys.yaml
- https://docs.cloud.google.com/iam/docs/keys-list-get
- https://docs.cloud.google.com/iam/docs/keys-create-delete
- https://cloud.google.com/blog/products/identity-security/help-keep-your-google-cloud-service-account-keys-safe
- https://docs.datadoghq.com/security/default_rules/def-000-2rk/
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/CloudIAM/rotate-service-account-user-managed-keys.html
- https://cloud.google.com/blog/products/identity-security/three-services-to-investigate-gcp-service-account-usage
- https://www.sohamkamani.com/cloud/gcp-authentication/
- https://stackoverflow.com/questions/59966620/how-do-i-get-public-key-of-a-user-managed-service-account-in-google-cloud-platfo
- https://stackoverflow.com/questions/66135018/how-to-distinguish-system-managed-key-and-customer-managed-key-in-google-cloud-p
- https://jryancanty.medium.com/stop-downloading-google-cloud-service-account-keys-1811d44a97d9
