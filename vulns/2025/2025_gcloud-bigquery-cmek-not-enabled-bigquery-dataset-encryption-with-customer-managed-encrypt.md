---
title: 'gcloud-bigquery-cmek-not-enabled: BigQuery Dataset Encryption with Customer-Managed Encryption Keys Not Enabled'
cve: ''
severity: 高危
type: ''
vendor: ''
product: gcloud bigquery
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/bigquery/gcloud-bigquery-cmek-not-enabled.yaml
biupoc_url: https://poc.biu.life/ti/-__3jDuIs9yw1LdvvLR06YjAir-HHO_C25w-K7T5rNzDEDMTTcGTYNQaiw-OCMsNJ2-Uqm52HvsS-kKHDpvntU06tVBTNXZnVBTa1PV4pfycZDv9jo-1OY0VirXMBhhbHgWbJ5ODibEIlLMCB7pu6zUglw
references:
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/BigQuery/dataset-encryption-cmek.html
- https://docs.cloud.google.com/bigquery/docs/customer-managed-encryption
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/bigquery/gcloud-bigquery-cmk-not-enabled.yaml
- https://orca.security/resources/blog/bigquery-dataset-without-cmek-encryption/
- https://cloud-kb.sentinelone.com/customer-managed-encryption-disabled-bigquery
- https://oneuptime.com/blog/post/2026-02-17-how-to-use-cmek-to-encrypt-bigquery-datasets-with-cloud-kms-keys-in-gcp/view
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/BigQuery/enable-table-encryption-with-cmks.html
- https://docs.datadoghq.com/security/default_rules/def-000-cju/
- https://stackoverflow.com/questions/67087075/bigquery-and-bq-load-overriding-the-default-dataset-csek-with-a-gmek-for-som
---

# gcloud-bigquery-cmek-not-enabled: BigQuery Dataset Encryption with Customer-Managed Encryption Keys Not Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/-__3jDuIs9yw1LdvvLR06YjAir-HHO_C25w-K7T5rNzDEDMTTcGTYNQaiw-OCMsNJ2-Uqm52HvsS-kKHDpvntU06tVBTNXZnVBTa1PV4pfycZDv9jo-1OY0VirXMBhhbHgWbJ5ODibEIlLMCB7pu6zUglw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：gcloud bigquery
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that all your Google Cloud BigQuery datasets are encrypted using Customer-Managed Encryption Keys (CMEKs) in order to have a more granular control over the dataset encryption/decryption process. Datasets not encrypted with CMEKs may expose sensitive data to higher risks.

## PoC

```yaml
id: gcloud-bigquery-cmek-not-enabled

info:
  name: BigQuery Dataset Encryption with Customer-Managed Encryption Keys Not Enabled
  author: princechaddha
  severity: high
  description: |
    Ensure that all your Google Cloud BigQuery datasets are encrypted using Customer-Managed Encryption Keys (CMEKs) in order to have a more granular control over the dataset encryption/decryption process. Datasets not encrypted with CMEKs may expose sensitive data to higher risks.
  impact: |
    Using Google-managed keys for dataset encryption limits control over the encryption process and may not meet compliance requirements that specify encryption key management policies.
  remediation: |
    Update the encryption configuration of your BigQuery datasets to use Customer-Managed Encryption Keys. This can be done by setting the 'defaultEncryptionConfiguration' property of each dataset to use a 'kmsKeyName' that you manage.
  reference:
    - https://cloud.google.com/bigquery/docs/customer-managed-encryption
  tags: cloud,devops,gcp,gcloud,bigquery,gcp-cloud-config

flow: |
  code(1)
  for(let projectId of iterate(template.projectIds)){
    set("projectId", projectId)
    code(2)
    for(let dataset of iterate(template.datasets)){
      set("datasetId", dataset)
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
      bq ls --project_id $projectId --format="prettyjson"

    extractors:
      - type: json
        name: datasets
        internal: true
        json:
          - '.[] | .datasetReference.datasetId'

  - engine:
      - sh
      - bash
    source: |
      bq show --format=prettyjson $projectId:$datasetId | jq '.defaultEncryptionConfiguration.kmsKeyName'

    matchers:
      - type: word
        words:
          - 'null'

    extractors:
      - type: dsl
        dsl:
          - '"Dataset without CMEK: " + datasetId + " in Project: " + projectId'
# digest: 4a0a004730450221009a940bc0e74b624a666bd31616a1c6271401d731875ab33a0da908d016dc5805022053028b9e545d9edddb5d9c5323ce52dc26a2baf3b756ce0086c36036eb1ed54e:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-bigquery-cmek-not-enabled-bigquery-dataset-encryption-with-customer-managed-encrypt.yaml`](../../pocs/2025/2025_gcloud-bigquery-cmek-not-enabled-bigquery-dataset-encryption-with-customer-managed-encrypt.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/bigquery/gcloud-bigquery-cmek-not-enabled.yaml
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/BigQuery/dataset-encryption-cmek.html
- https://docs.cloud.google.com/bigquery/docs/customer-managed-encryption
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/bigquery/gcloud-bigquery-cmk-not-enabled.yaml
- https://orca.security/resources/blog/bigquery-dataset-without-cmek-encryption/
- https://cloud-kb.sentinelone.com/customer-managed-encryption-disabled-bigquery
- https://oneuptime.com/blog/post/2026-02-17-how-to-use-cmek-to-encrypt-bigquery-datasets-with-cloud-kms-keys-in-gcp/view
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/BigQuery/enable-table-encryption-with-cmks.html
- https://docs.datadoghq.com/security/default_rules/def-000-cju/
- https://stackoverflow.com/questions/67087075/bigquery-and-bq-load-overriding-the-default-dataset-csek-with-a-gmek-for-som
