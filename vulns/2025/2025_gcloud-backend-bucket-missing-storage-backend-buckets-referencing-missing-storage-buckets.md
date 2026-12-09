---
title: 'gcloud-backend-bucket-missing-storage: Backend Buckets Referencing Missing Storage Buckets'
cve: ''
severity: 高危
type: ''
vendor: ''
product: gcloud-backend
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/cdn/gcloud-backend-bucket-missing-storage.yaml
biupoc_url: https://poc.biu.life/ti/4POSpkMvFV78NFOtfBcLLES3oF9fHg492YbpwhnPRz50BQkHmQf78ijEoxSaxyCC5-nCTDhNkX03ju76IDTf3bin028nfmaZ2TFzdMBsE6mN55DM2ksN1to
references:
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/CloudCDN/backend-bucket-missing-storage-bucket.html
- https://www.binadox.com/blog/binadox-article-backend-bucket-missing-storage-bucket/
- https://docs.cloud.google.com/load-balancing/docs/backend-bucket
- https://discuss.google.dev/t/cloud-load-balancer-cannot-find-backend-bucket/128109
- https://oneuptime.com/blog/post/2026-02-17-how-to-configure-backend-buckets-with-cloud-storage-behind-a-gcp-load-balancer/view
---

# gcloud-backend-bucket-missing-storage: Backend Buckets Referencing Missing Storage Buckets

> 数据来源：[BiuPoC](https://poc.biu.life/ti/4POSpkMvFV78NFOtfBcLLES3oF9fHg492YbpwhnPRz50BQkHmQf78ijEoxSaxyCC5-nCTDhNkX03ju76IDTf3bin028nfmaZ2TFzdMBsE6mN55DM2ksN1to) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：gcloud-backend
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that your Cloud CDN backend buckets are referencing existing storage buckets in order to be able to deliver static content efficiently from the nearest edge location to users, reducing latency and improving performance.

## PoC

```yaml
id: gcloud-backend-bucket-missing-storage

info:
  name: Backend Buckets Referencing Missing Storage Buckets
  author: princechaddha
  severity: high
  description: |
    Ensure that your Cloud CDN backend buckets are referencing existing storage buckets in order to be able to deliver static content efficiently from the nearest edge location to users, reducing latency and improving performance.
  impact: |
    Referencing missing storage buckets can lead to a failure in content delivery, increased latency, and a poor user experience.
  remediation: |
    Verify that each backend bucket is referencing an existing storage bucket. Update the Cloud CDN backend bucket configuration to point to valid and existing storage buckets.
  reference:
    - https://cloud.google.com/cdn/docs/backends
  tags: cloud,devops,gcp,gcloud,cdn,cloud-cdn,gcp-cloud-config

flow: |
  code(1)
  for(let projectId of iterate(template.projectIds)){
    set("projectId", projectId)
    code(2)
    for(let urlMap of iterate(template.urlMaps)){
      set("urlMapName", urlMap)
      code(3)
      for(let backendBucket of iterate(template.backendBuckets)){
        set("backendBucketName", backendBucket)
        code(4)
      }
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
      gcloud compute url-maps list --project $projectId --format="json(name,defaultService)"

    extractors:
      - type: json
        name: urlMaps
        internal: true
        json:
          - '.[].name'

  - engine:
      - sh
      - bash
    source: |
      gcloud compute backend-buckets describe $backendBucket --project $projectId --format="json(bucketName)"

    extractors:
      - type: json
        name: backendBuckets
        internal: true
        json:
          - '.bucketName'

  - engine:
      - sh
      - bash
    source: |
      gcloud storage buckets describe gs://$backendBucket --project $projectId

    matchers:
      - type: word
        words:
          - "404"

    extractors:
      - type: dsl
        dsl:
          - '"Missing Storage Bucket for Backend Bucket: " + backendBucketName + " in URL Map: " + urlMapName + " of Project: " + projectId'
# digest: 490a0046304402200355352b429e76a66451d939e03a1c0176ce597104577c63526d81f01df76f9d022020fdd9dd953445d97ee9c8bd8261109a157494c1e29cce407fb36af3d30856da:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-backend-bucket-missing-storage-backend-buckets-referencing-missing-storage-buckets.yaml`](../../pocs/2025/2025_gcloud-backend-bucket-missing-storage-backend-buckets-referencing-missing-storage-buckets.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/cdn/gcloud-backend-bucket-missing-storage.yaml
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/CloudCDN/backend-bucket-missing-storage-bucket.html
- https://www.binadox.com/blog/binadox-article-backend-bucket-missing-storage-bucket/
- https://docs.cloud.google.com/load-balancing/docs/backend-bucket
- https://discuss.google.dev/t/cloud-load-balancer-cannot-find-backend-bucket/128109
- https://oneuptime.com/blog/post/2026-02-17-how-to-configure-backend-buckets-with-cloud-storage-behind-a-gcp-load-balancer/view
