---
title: 'gcloud-secure-cors-configuration: Secure CORS Configuration for Cloud Storage Buckets'
cve: ''
severity: 中危
type: ''
vendor: ''
product: gcloud secure cors configuration
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/storage/gcloud-secure-cors-configuration.yaml
biupoc_url: https://poc.biu.life/ti/M4VLBttu54BqZ8Shl2fW8d-mztB5JU8orOZGwskOM2xY4khNGxl_A-lhKeYrS7OyfHsxsIkPwWuDe0dXHZt7YMWPQfVDi69rbagthpU_-eGaubwONt23AhpptiU
references:
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/CloudStorage/secure-cors-configuration.html
- https://www.youtube.com/watch?v=AgbAjpY7J5o
- https://github.com/lavishsheth/code/blob/main/Configure%20Secure%20CORS%20for%20Cloud%20Storage
- https://docs.cloud.google.com/storage/docs/using-cors
- https://docs.cloud.google.com/storage/docs/cors-configurations
- https://oneuptime.com/blog/post/2026-02-17-how-to-configure-cors-policies-on-google-cloud-storage-buckets/view
---

# gcloud-secure-cors-configuration: Secure CORS Configuration for Cloud Storage Buckets

> 数据来源：[BiuPoC](https://poc.biu.life/ti/M4VLBttu54BqZ8Shl2fW8d-mztB5JU8orOZGwskOM2xY4khNGxl_A-lhKeYrS7OyfHsxsIkPwWuDe0dXHZt7YMWPQfVDi69rbagthpU_-eGaubwONt23AhpptiU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：gcloud secure cors configuration
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that Cross-Origin Resource Sharing (CORS) configuration set for your Google Cloud Storage buckets only allows trusted origins to prevent unauthorized data access from web applications. The trusted, authorized origins must be configured according to your organization's policy.

## PoC

```yaml
id: gcloud-secure-cors-configuration

info:
  name: Secure CORS Configuration for Cloud Storage Buckets
  author: princechaddha
  severity: medium
  description: |
    Ensure that Cross-Origin Resource Sharing (CORS) configuration set for your Google Cloud Storage buckets only allows trusted origins to prevent unauthorized data access from web applications. The trusted, authorized origins must be configured according to your organization's policy.
  impact: |
    Improper CORS configuration can allow unauthorized web applications to access sensitive data stored in your Cloud Storage buckets.
  remediation: |
    Update the CORS configuration for your Cloud Storage buckets to only allow trusted origins defined by your organization’s policy.
  reference:
    - https://cloud.google.com/storage/docs/configuring-cors
  tags: cloud,devops,gcp,gcloud,google-cloud-storage,cors,security,gcp-cloud-config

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
      gcloud storage buckets list --project $projectId --format="json(name)"

    extractors:
      - type: json
        name: buckets
        internal: true
        json:
          - '.[].name'

  - engine:
      - sh
      - bash
    source: |
      gcloud storage buckets describe gs://$bucketName --format="json(cors_config[].origin)" | jq -r '.[]? // "null"'

    matchers:
      - type: word
        words:
          - 'null'

    extractors:
      - type: dsl
        dsl:
          - '"The CORS configuration for the bucket " + bucketName + " in project " + projectId + " is either not set or includes unauthorized origins."'
# digest: 490a00463044022050e65bff1ef6759a0b3755b753e29f72a4574d974eee26a043ac0136ba47bc2402204210b2bbdca4898db2eb053ba84de7f4c084d0ffbc04f8d1b2c85f98afc5408d:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-secure-cors-configuration-secure-cors-configuration-for-cloud-storage-buckets.yaml`](../../pocs/2025/2025_gcloud-secure-cors-configuration-secure-cors-configuration-for-cloud-storage-buckets.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/storage/gcloud-secure-cors-configuration.yaml
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/CloudStorage/secure-cors-configuration.html
- https://www.youtube.com/watch?v=AgbAjpY7J5o
- https://github.com/lavishsheth/code/blob/main/Configure%20Secure%20CORS%20for%20Cloud%20Storage
- https://docs.cloud.google.com/storage/docs/using-cors
- https://docs.cloud.google.com/storage/docs/cors-configurations
- https://oneuptime.com/blog/post/2026-02-17-how-to-configure-cors-policies-on-google-cloud-storage-buckets/view
