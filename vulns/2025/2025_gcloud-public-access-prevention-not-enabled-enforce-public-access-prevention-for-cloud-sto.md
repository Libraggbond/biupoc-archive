---
title: 'gcloud-public-access-prevention-not-enabled: Enforce Public Access Prevention for Cloud Storage Buckets'
cve: ''
severity: 高危
type: ''
vendor: ''
product: gcloud
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/storage/gcloud-public-access-prevention-not-enabled.yaml
biupoc_url: https://poc.biu.life/ti/nT12q46U__opzPbA85DyEe9m3d7tFt3uXkbnSVO48VV1sXWNZND9S8iBw_WPRrNfBnybIEy8YHtZx3GogELrN43FwgfoenuLK_HAqQlQ7fV1-z-aJ3r-mJt9_YZlHAdGhWPd7q4kOqw1C-o
references:
- https://docs.cloud.google.com/storage/docs/public-access-prevention
- https://docs.cloud.google.com/storage/docs/using-public-access-prevention
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/CloudStorage/enforce-public-access-prevention.html
- https://www.binadox.com/blog/binadox-article-enforce-public-access-prevention/
- https://stackql.io/blog/preventing-public-access-for-gcs-buckets
- https://oneuptime.com/blog/post/2026-02-17-how-to-enable-and-configure-uniform-bucket-level-access-in-google-cloud-storage/view
- https://haxoris.com/haxoris-wiki/cloud-vulnerabilities/gcp/gcs-public-buckets
- https://medium.com/@_bonhomie/how-to-restrict-public-access-to-a-bucket-in-google-cloud-storage-94001cbe016d
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/google-cloud-policies/google-cloud-general-policies/bc-google-cloud-114
---

# gcloud-public-access-prevention-not-enabled: Enforce Public Access Prevention for Cloud Storage Buckets

> 数据来源：[BiuPoC](https://poc.biu.life/ti/nT12q46U__opzPbA85DyEe9m3d7tFt3uXkbnSVO48VV1sXWNZND9S8iBw_WPRrNfBnybIEy8YHtZx3GogELrN43FwgfoenuLK_HAqQlQ7fV1-z-aJ3r-mJt9_YZlHAdGhWPd7q4kOqw1C-o) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：gcloud
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that the Public Access Prevention feature is enabled for your Google Cloud Storage buckets to restrict public access and protect sensitive data from accidental or malicious exposure.

## PoC

```yaml
id: gcloud-public-access-prevention-not-enabled

info:
  name: Enforce Public Access Prevention for Cloud Storage Buckets
  author: princechaddha
  severity: high
  description: |
    Ensure that the Public Access Prevention feature is enabled for your Google Cloud Storage buckets to restrict public access and protect sensitive data from accidental or malicious exposure.
  impact: |
    Without Public Access Prevention, sensitive data stored in your Cloud Storage buckets may be publicly accessible, leading to potential data breaches.
  remediation: |
    Enable the Public Access Prevention feature for your Cloud Storage buckets to restrict public access and secure your data.
  reference:
    - https://cloud.google.com/storage/docs/public-access-prevention
  tags: cloud,devops,gcp,gcloud,google-cloud-storage,security,public-access-prevention,gcp-cloud-config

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
          - ".[].projectId"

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
          - ".[].name"

  - engine:
      - sh
      - bash
    source: |
      gcloud storage buckets describe gs://$bucketName --format="json(public_access_prevention)" | jq -r '. // "null"'

    matchers:
      - type: word
        negative: true
        words:
          - "inherited"
          - "enforced"

    extractors:
      - type: dsl
        dsl:
          - '"Public Access Prevention is not enabled for the bucket " + bucketName + " in project " + projectId'
# digest: 4a0a00473045022100f5da0436a6b329b1bc22187624b39ca6eb16b8b7b500bad99158786c701d90c502200188b5517fb363ee7790049fc05f8d63ae6d8a23dc1763481b8bc1bc1333d301:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-public-access-prevention-not-enabled-enforce-public-access-prevention-for-cloud-sto.yaml`](../../pocs/2025/2025_gcloud-public-access-prevention-not-enabled-enforce-public-access-prevention-for-cloud-sto.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/storage/gcloud-public-access-prevention-not-enabled.yaml
- https://docs.cloud.google.com/storage/docs/public-access-prevention
- https://docs.cloud.google.com/storage/docs/using-public-access-prevention
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/CloudStorage/enforce-public-access-prevention.html
- https://www.binadox.com/blog/binadox-article-enforce-public-access-prevention/
- https://stackql.io/blog/preventing-public-access-for-gcs-buckets
- https://oneuptime.com/blog/post/2026-02-17-how-to-enable-and-configure-uniform-bucket-level-access-in-google-cloud-storage/view
- https://haxoris.com/haxoris-wiki/cloud-vulnerabilities/gcp/gcs-public-buckets
- https://medium.com/@_bonhomie/how-to-restrict-public-access-to-a-bucket-in-google-cloud-storage-94001cbe016d
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/google-cloud-policies/google-cloud-general-policies/bc-google-cloud-114
