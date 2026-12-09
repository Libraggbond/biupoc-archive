---
title: 'gcloud-bigquery-public-datasets: Publicly Accessible BigQuery Datasets'
cve: ''
severity: 高危
type: ''
vendor: ''
product: gcloud bigquery public datasets
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/bigquery/gcloud-bigquery-public-datasets.yaml
biupoc_url: https://poc.biu.life/ti/ioSvb3vEDmzyez4zfGL5Cw-3TGqAwFL1Xv9HwHTKuYibnU0FyQ3YfqV9ttajaPur_W5Drt_PO9Va_vfiNgYpIE4tVZomO3mG9XKewHXSxmQrn8fh
references:
- https://docs.cloud.google.com/bigquery/public-data
- https://cloud.google.com/datasets
- https://console.cloud.google.com/marketplace/browse?filter=solution-type:dataset
- https://console.cloud.google.com/bigquery?p=bigquery-public-data
- https://www.owox.com/blog/articles/bigquery-public-datasets
- https://medium.com/@yu51a5/bigquery-programmatic-access-hello-stack-overflow-data-in-bigquery-world-query-5d0806e146a9
- https://cloud.google.com/application/web3/learn/bigquery-public-datasets
- https://optimizesmart.com/blog/how-to-access-bigquery-public-data-sets/
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/BigQuery/publicly-accessible-big-query-datasets.html
---

# gcloud-bigquery-public-datasets: Publicly Accessible BigQuery Datasets

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ioSvb3vEDmzyez4zfGL5Cw-3TGqAwFL1Xv9HwHTKuYibnU0FyQ3YfqV9ttajaPur_W5Drt_PO9Va_vfiNgYpIE4tVZomO3mG9XKewHXSxmQrn8fh) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：gcloud bigquery public datasets
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure there are no anonymously and/or publicly accessible BigQuery datasets available within your Google Cloud Platform (GCP) account. Google Cloud BigQuery datasets have Identity and Access Management (IAM) policies configured to determine who can have access to these resources. To refuse access from anonymous and public users, remove the bindings for "allUsers" and "allAuthenticatedUsers" members from the IAM policy associated with your datasets.

## PoC

```yaml
id: gcloud-bigquery-public-datasets

info:
  name: Publicly Accessible BigQuery Datasets
  author: princechaddha
  severity: high
  description: |
    Ensure there are no anonymously and/or publicly accessible BigQuery datasets available within your Google Cloud Platform (GCP) account. Google Cloud BigQuery datasets have Identity and Access Management (IAM) policies configured to determine who can have access to these resources. To refuse access from anonymous and public users, remove the bindings for "allUsers" and "allAuthenticatedUsers" members from the IAM policy associated with your datasets.
  impact: |
    Publicly accessible BigQuery datasets can lead to unauthorized data access or data leaks. Ensuring that access is restricted helps maintain the integrity and confidentiality of your data.
  remediation: |
    Update the IAM policies for each BigQuery dataset to remove "allUsers" and "allAuthenticatedUsers". This action will ensure that datasets are not exposed to any user on the internet or authenticated users not explicitly granted permission.
  reference:
    - https://cloud.google.com/bigquery/docs/managing-dataset-access
  tags: cloud,devops,gcp,gcloud,bigquery,gcp-cloud-config

flow: |
  code(1)
  for(let projectId of iterate(template.projectIds)){
    set("projectId", projectId)
    code(2)
    for(let datasetId of iterate(template.datasetIds)){
      set("datasetId", datasetId)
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
      bq ls --project_id $projectId --format=json

    extractors:
      - type: json
        name: datasetIds
        internal: true
        json:
          - '.[].datasetId'

  - engine:
      - sh
      - bash
    source: |
      bq show --format=prettyjson $projectId:$datasetId | jq '.access[] | select(.role != null and (.specialGroup == "allUsers" or .specialGroup == "allAuthenticatedUsers")) | .role'

    matchers:
      - type: word
        words:
          - 'roles/bigquery.dataViewer'
          - 'roles/bigquery.dataEditor'
          - 'roles/bigquery.dataOwner'
        condition: or

    extractors:
      - type: dsl
        dsl:
          - '"Publicly Accessible BigQuery Dataset: " + datasetId + " in Project: " + projectId'
# digest: 490a004630440220244f74cd6bc6aa70ae3f127aab2e43cee539141d4eaf7c460ba11126ce1d46ed02202d883b802f8d9610b05efe7ff9d09e24acde57969de692f527722f4cf7f7de53:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-bigquery-public-datasets-publicly-accessible-bigquery-datasets.yaml`](../../pocs/2025/2025_gcloud-bigquery-public-datasets-publicly-accessible-bigquery-datasets.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/bigquery/gcloud-bigquery-public-datasets.yaml
- https://docs.cloud.google.com/bigquery/public-data
- https://cloud.google.com/datasets
- https://console.cloud.google.com/marketplace/browse?filter=solution-type:dataset
- https://console.cloud.google.com/bigquery?p=bigquery-public-data
- https://www.owox.com/blog/articles/bigquery-public-datasets
- https://medium.com/@yu51a5/bigquery-programmatic-access-hello-stack-overflow-data-in-bigquery-world-query-5d0806e146a9
- https://cloud.google.com/application/web3/learn/bigquery-public-datasets
- https://optimizesmart.com/blog/how-to-access-bigquery-public-data-sets/
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/BigQuery/publicly-accessible-big-query-datasets.html
