---
title: 'gcloud-org-sql-default-encryption: Default Google-Managed Encryption for Cloud SQL Not Restricted'
cve: ''
severity: 中危
type: ''
vendor: ''
product: Google Cloud SQL
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/resourcemanager/gcloud-org-sql-default-encryption.yaml
biupoc_url: https://poc.biu.life/ti/jUC_PnOSZKS83LYoHmTd7y3f0yqV6Ng_YVyni1RGWSIA774GhRw6tNAeMuanxVe-j-qDuvGuZOk0KP0J7Iz1-QlH_o8cZjN2ihecwcH4szTJNo55huDsUNA8FO96oK8aLFLIOx4A7cWzbCAk
references:
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/ResourceManager/restrict-default-encryption-for-sql-instances.html
- https://docs.cloud.google.com/sql/docs/mysql/org-policy/org-policy
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/resourcemanager/gcloud-org-sql-default-encryption.yaml
- https://www.binadox.com/blog/binadox-article-restrict-default-encryption-for-sql-instances/
- https://cloud.google.com/sql/docs/sqlserver/cmek
---

# gcloud-org-sql-default-encryption: Default Google-Managed Encryption for Cloud SQL Not Restricted

> 数据来源：[BiuPoC](https://poc.biu.life/ti/jUC_PnOSZKS83LYoHmTd7y3f0yqV6Ng_YVyni1RGWSIA774GhRw6tNAeMuanxVe-j-qDuvGuZOk0KP0J7Iz1-QlH_o8cZjN2ihecwcH4szTJNo55huDsUNA8FO96oK8aLFLIOx4A7cWzbCAk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Google Cloud SQL
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that the use of Google-managed encryption keys for Cloud SQL database instances is disabled at the GCP organization level in order to enforce the use of Customer-Managed Keys (CMKs) and have full control over SQL database encryption/decryption process. Note: This organization policy is not retroactive, therefore any existing database instances using Google-managed encryption are not impacted unless they are updated or refreshed.

## PoC

```yaml
id: gcloud-org-sql-default-encryption

info:
  name: Default Google-Managed Encryption for Cloud SQL Not Restricted
  author: princechaddha
  severity: medium
  description: |
    Ensure that the use of Google-managed encryption keys for Cloud SQL database instances is disabled at the GCP organization level in order to enforce the use of Customer-Managed Keys (CMKs) and have full control over SQL database encryption/decryption process. Note: This organization policy is not retroactive, therefore any existing database instances using Google-managed encryption are not impacted unless they are updated or refreshed.
  impact: |
    By default, Google-managed encryption is allowed for all Cloud SQL instances. Without enforcing CMK usage, you have less control over the encryption keys that protect your SQL databases.
  remediation: |
    Enable the "Restrict Default Google-Managed Encryption for Cloud SQL Instances" policy at the organization level using the 'gcloud alpha resource-manager org-policies enable-enforce' command with the sql.disableDefaultEncryptionCreation constraint.
  reference:
    - https://www.trendmicro.com/cloudoneconformity/knowledge-base/gcp/ResourceManager/restrict-default-encryption-for-sql-instances.html
    - https://cloud.google.com/sql/docs/mysql/customer-managed-encryption-keys
  tags: cloud,devops,gcp,gcloud,resourcemanager,security,sql,encryption,cmk,gcp-cloud-config

flow: |
  code(1)
  for(let orgId of iterate(template.orgIds)){
    set("orgId", orgId)
    code(2)
  }

self-contained: true

code:
  - engine:
      - sh
      - bash
    source: |
      gcloud organizations list --format="json(name)"

    extractors:
      - type: json
        name: orgIds
        internal: true
        json:
          - '.[].name'

  - engine:
      - sh
      - bash
    source: |
      gcloud alpha resource-manager org-policies describe sql.disableDefaultEncryptionCreation --organization=$orgId --effective --format="json(booleanPolicy)"

    matchers:
      - type: word
        words:
          - "{}"

    extractors:
      - type: dsl
        dsl:
          - '"Organization " + orgId + " has not disabled default Google-managed encryption for Cloud SQL instances"'
# digest: 490a004630440220760e07a25881e95d2eb87587533b0006f50a3852c3f5931147ccebc88903316d02200148c895cf90b515d22e6e9371ab75c1e71c3202615ed1c6b8b1589b175696d1:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-org-sql-default-encryption-default-google-managed-encryption-for-cloud-sql-not-rest.yaml`](../../pocs/2025/2025_gcloud-org-sql-default-encryption-default-google-managed-encryption-for-cloud-sql-not-rest.yaml)


## 参考链接

- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/ResourceManager/restrict-default-encryption-for-sql-instances.html
- https://docs.cloud.google.com/sql/docs/mysql/org-policy/org-policy
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/resourcemanager/gcloud-org-sql-default-encryption.yaml
- https://www.binadox.com/blog/binadox-article-restrict-default-encryption-for-sql-instances/
- https://cloud.google.com/sql/docs/sqlserver/cmek
