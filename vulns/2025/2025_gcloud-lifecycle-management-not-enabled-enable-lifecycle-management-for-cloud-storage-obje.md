---
title: 'gcloud-lifecycle-management-not-enabled: Enable Lifecycle Management for Cloud Storage Objects'
cve: ''
severity: 中危
type: ''
vendor: ''
product: gcloud
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/storage/gcloud-lifecycle-management-not-enabled.yaml
biupoc_url: https://poc.biu.life/ti/zHhYrWSGM5v1wPVjOUgrJBIPssWoKG47sMUn1RRtXzJtOdYyP4mRYBm1WCS2YoeS9ZSnCQrSdqSoZ-YpizxToIqxQCj1ySa8yEGlsPy5bYh2hx_u4fmJs_yfizuRZIq7jL0
references:
- https://docs.cloud.google.com/storage/docs/managing-lifecycles
- https://docs.cloud.google.com/storage/docs/lifecycle
- https://oneuptime.com/blog/post/2026-02-17-how-to-set-up-object-lifecycle-management-rules-in-google-cloud-storage/view
- https://www.binadox.com/blog/binadox-article-enable-lifecycle-management/
- https://hub.prowler.com/check/cloudstorage_bucket_lifecycle_management_enabled
- https://stackoverflow.com/questions/77492938/how-can-i-configure-the-lifecycle-management-for-automatic-deletion-of-logs-in-g
- https://medium.com/google-cloud/google-cloud-storage-object-life-cycle-management-part-1-5da48da8854a
- https://cloud.google.com/blog/products/storage-data-transfer/cloud-storage-gets-new-olm-rules
---

# gcloud-lifecycle-management-not-enabled: Enable Lifecycle Management for Cloud Storage Objects

> 数据来源：[BiuPoC](https://poc.biu.life/ti/zHhYrWSGM5v1wPVjOUgrJBIPssWoKG47sMUn1RRtXzJtOdYyP4mRYBm1WCS2YoeS9ZSnCQrSdqSoZ-YpizxToIqxQCj1ySa8yEGlsPy5bYh2hx_u4fmJs_yfizuRZIq7jL0) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：gcloud
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that your Google Cloud Storage buckets are configured with lifecycle management rules to optimize object management and reduce storage costs. Lifecycle management rules help automate actions such as downgrading or deleting older objects based on user-defined conditions.

## PoC

```yaml
id: gcloud-lifecycle-management-not-enabled

info:
  name: Enable Lifecycle Management for Cloud Storage Objects
  author: princechaddha
  severity: medium
  description: |
    Ensure that your Google Cloud Storage buckets are configured with lifecycle management rules to optimize object management and reduce storage costs. Lifecycle management rules help automate actions such as downgrading or deleting older objects based on user-defined conditions.
  impact: |
    Without lifecycle management, your storage costs may increase due to older objects occupying space unnecessarily, and object management becomes less efficient.
  remediation: |
    Enable lifecycle management rules for your Cloud Storage buckets to automate actions like deleting or downgrading storage class of objects based on conditions.
  reference:
    - https://cloud.google.com/storage/docs/lifecycle
  tags: cloud,devops,gcp,gcloud,google-cloud-storage,lifecycle-management,cost-optimization,gcp-cloud-config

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
      gsutil lifecycle get $bucketName

    matchers:
      - type: word
        words:
          - 'no lifecycle configuration'

    extractors:
      - type: dsl
        dsl:
          - '"The bucket " + bucketName + " in project " + projectId + " does not have lifecycle management rules enabled."'
# digest: 4a0a00473045022100cf4cc3e7348b578f7491cd7526f1c375548cb7ef4d742bb001312bc6c51322a202207b414327ca9c5d8845f25fd73ccb754485f0598ab5db4ebc460752ff15e20752:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-lifecycle-management-not-enabled-enable-lifecycle-management-for-cloud-storage-obje.yaml`](../../pocs/2025/2025_gcloud-lifecycle-management-not-enabled-enable-lifecycle-management-for-cloud-storage-obje.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/storage/gcloud-lifecycle-management-not-enabled.yaml
- https://docs.cloud.google.com/storage/docs/managing-lifecycles
- https://docs.cloud.google.com/storage/docs/lifecycle
- https://oneuptime.com/blog/post/2026-02-17-how-to-set-up-object-lifecycle-management-rules-in-google-cloud-storage/view
- https://www.binadox.com/blog/binadox-article-enable-lifecycle-management/
- https://hub.prowler.com/check/cloudstorage_bucket_lifecycle_management_enabled
- https://stackoverflow.com/questions/77492938/how-can-i-configure-the-lifecycle-management-for-automatic-deletion-of-logs-in-g
- https://medium.com/google-cloud/google-cloud-storage-object-life-cycle-management-part-1-5da48da8854a
- https://cloud.google.com/blog/products/storage-data-transfer/cloud-storage-gets-new-olm-rules
