---
title: 'gcloud-insufficient-data-retention-period: Check for Sufficient Data Retention Period for Cloud Storage Buckets'
cve: ''
severity: 中危
type: ''
vendor: ''
product: gcloud
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/storage/gcloud-insufficient-data-retention-period.yaml
biupoc_url: https://poc.biu.life/ti/d-Oinfr3y9J1CEsUVlmj7JuSEgQxyQb2Kb-CBBld2qgO8aDgiOEPhQ7jex7lJDIUct0ImO-RLvbIoM_WCEiw1sNC9ISSbMY0c6kzuiaand8EJ_AXc7OOV7Ef2FNzFxcs7wfpFYLpWsrSwCcy
references:
- https://hub.prowler.com/check/cloudstorage_bucket_sufficient_retention_period
- https://github.com/prowler-cloud/prowler/blob/master/prowler/providers/gcp/services/cloudstorage/cloudstorage_bucket_sufficient_retention_period/cloudstorage_bucket_sufficient_retention_period.metadata.json
- https://docs.cloud.google.com/storage/docs/using-bucket-lock
- https://www.netapp.com/blog/gcp-cvo-blg-google-cloud-storage-retention-policy-a-how-to-guide/
- https://oneuptime.com/blog/post/2026-02-17-how-to-set-up-retention-policies-and-bucket-lock-in-google-cloud-storage/view
- https://cloud.google.com/blog/products/storage-data-transfer/introducing-cloud-storage-object-retention-lock
- https://www.binadox.com/blog/binadox-article-logging-bucket-sufficient-retention-period/
---

# gcloud-insufficient-data-retention-period: Check for Sufficient Data Retention Period for Cloud Storage Buckets

> 数据来源：[BiuPoC](https://poc.biu.life/ti/d-Oinfr3y9J1CEsUVlmj7JuSEgQxyQb2Kb-CBBld2qgO8aDgiOEPhQ7jex7lJDIUct0ImO-RLvbIoM_WCEiw1sNC9ISSbMY0c6kzuiaand8EJ_AXc7OOV7Ef2FNzFxcs7wfpFYLpWsrSwCcy) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：gcloud
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that the objects stored within your Google Cloud Storage buckets have a sufficient data retention period configured to meet security and compliance requirements. Retention policies prevent the deletion or modification of objects for a specified duration.

## PoC

```yaml
id: gcloud-insufficient-data-retention-period

info:
  name: Check for Sufficient Data Retention Period for Cloud Storage Buckets
  author: princechaddha
  severity: medium
  description: |
    Ensure that the objects stored within your Google Cloud Storage buckets have a sufficient data retention period configured to meet security and compliance requirements. Retention policies prevent the deletion or modification of objects for a specified duration.
  impact: |
    Insufficient retention periods can lead to data being prematurely deleted, resulting in potential security, compliance, and operational risks.
  remediation: |
    Configure a sufficient data retention period for your Google Cloud Storage buckets based on your organization's security and compliance policies.
  reference:
    - https://cloud.google.com/storage/docs/bucket-lock
  tags: cloud,devops,gcp,gcloud,google-cloud-storage,retention,security,compliance,gcp-cloud-config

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
      gsutil retention get $bucketName

    matchers:
      - type: word
        words:
          - 'no Retention Policy'

    extractors:
      - type: dsl
        dsl:
          - '"The bucket " + bucketName + " in project " + projectId + " does not have a sufficient retention period configured or the retention policy is unlocked."'
# digest: 4a0a0047304502207f5416cd328cd9c1c6aaf0c142bec14b386177b045f39f031b1d4e49bda28530022100e769e089a1df86a265f135fb02e6f6c875b33d3fed709e1ae6ff6f1690990656:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-insufficient-data-retention-period-check-for-sufficient-data-retention-period-for-c.yaml`](../../pocs/2025/2025_gcloud-insufficient-data-retention-period-check-for-sufficient-data-retention-period-for-c.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/storage/gcloud-insufficient-data-retention-period.yaml
- https://hub.prowler.com/check/cloudstorage_bucket_sufficient_retention_period
- https://github.com/prowler-cloud/prowler/blob/master/prowler/providers/gcp/services/cloudstorage/cloudstorage_bucket_sufficient_retention_period/cloudstorage_bucket_sufficient_retention_period.metadata.json
- https://docs.cloud.google.com/storage/docs/using-bucket-lock
- https://www.netapp.com/blog/gcp-cvo-blg-google-cloud-storage-retention-policy-a-how-to-guide/
- https://oneuptime.com/blog/post/2026-02-17-how-to-set-up-retention-policies-and-bucket-lock-in-google-cloud-storage/view
- https://cloud.google.com/blog/products/storage-data-transfer/introducing-cloud-storage-object-retention-lock
- https://www.binadox.com/blog/binadox-article-logging-bucket-sufficient-retention-period/
