---
title: 'gcloud-object-versioning-not-enabled: Enable Object Versioning for Cloud Storage Buckets'
cve: ''
severity: 中危
type: ''
vendor: ''
product: gcloud
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/storage/gcloud-object-versioning-not-enabled.yaml
biupoc_url: https://poc.biu.life/ti/ntL96FWD8iFr_1Qgf4n5XXbYg0hSXJgS5eSvVOsfeGem3BZQ9XZCe20OFE02SntlBVTYXvpfi-pFRmcfUEys_DYacTpLrqeg3xbrAUbzJIiXWi5xjv86EjQAsRMLH1V05A
references:
- https://docs.cloud.google.com/storage/docs/using-object-versioning
- https://docs.cloud.google.com/storage/docs/object-versioning
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/CloudStorage/enable-versioning.html
- https://oneuptime.com/blog/post/2026-02-17-how-to-enable-and-manage-object-versioning-in-google-cloud-storage/view
- https://cloud-kb.sentinelone.com/migration/cloud-storage-bucket-versioning-disabled
- https://guides.spectralops.io/docs/tfgcp060
- https://hub.prowler.com/check/cloudstorage_bucket_versioning_enabled
- https://docs.cloud.google.com/storage/docs/using-versioned-objects
---

# gcloud-object-versioning-not-enabled: Enable Object Versioning for Cloud Storage Buckets

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ntL96FWD8iFr_1Qgf4n5XXbYg0hSXJgS5eSvVOsfeGem3BZQ9XZCe20OFE02SntlBVTYXvpfi-pFRmcfUEys_DYacTpLrqeg3xbrAUbzJIiXWi5xjv86EjQAsRMLH1V05A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：gcloud
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that your Cloud Storage buckets are configured with object versioning to protect your object data from being overwritten or accidentally deleted. Object versioning allows multiple variants of an object to be stored in the same bucket, enabling data recovery and restoration.

## PoC

```yaml
id: gcloud-object-versioning-not-enabled

info:
  name: Enable Object Versioning for Cloud Storage Buckets
  author: princechaddha
  severity: medium
  description: |
    Ensure that your Cloud Storage buckets are configured with object versioning to protect your object data from being overwritten or accidentally deleted. Object versioning allows multiple variants of an object to be stored in the same bucket, enabling data recovery and restoration.
  impact: |
    Without object versioning, data loss or accidental overwrites cannot be recovered, leading to potential operational disruptions or compliance issues.
  remediation: |
    Enable object versioning for your Cloud Storage buckets to preserve object versions and allow for data recovery.
  reference:
    - https://cloud.google.com/storage/docs/object-versioning
  tags: cloud,devops,gcp,gcloud,google-cloud-storage,object-versioning,backup,gcp-cloud-config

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
      gsutil versioning get $bucketName

    matchers:
      - type: word
        words:
          - 'Suspended'

    extractors:
      - type: dsl
        dsl:
          - '"Object versioning is not enabled for the bucket " + bucketName + " in project " + projectId'
# digest: 490a004630440220477f24518070b2a6dfce93bdcd2563f055d3da0a95ec935418b97a3768728a7e02205b8995667957a9d1897cecc1ea9749b5e28e5d026780823cee7f969aab1cdb37:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-object-versioning-not-enabled-enable-object-versioning-for-cloud-storage-buckets.yaml`](../../pocs/2025/2025_gcloud-object-versioning-not-enabled-enable-object-versioning-for-cloud-storage-buckets.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/storage/gcloud-object-versioning-not-enabled.yaml
- https://docs.cloud.google.com/storage/docs/using-object-versioning
- https://docs.cloud.google.com/storage/docs/object-versioning
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/CloudStorage/enable-versioning.html
- https://oneuptime.com/blog/post/2026-02-17-how-to-enable-and-manage-object-versioning-in-google-cloud-storage/view
- https://cloud-kb.sentinelone.com/migration/cloud-storage-bucket-versioning-disabled
- https://guides.spectralops.io/docs/tfgcp060
- https://hub.prowler.com/check/cloudstorage_bucket_versioning_enabled
- https://docs.cloud.google.com/storage/docs/using-versioned-objects
