---
title: 'gcloud-uniform-bucket-level-access-not-enabled: Enable Uniform Bucket-Level Access for Cloud Storage Buckets'
cve: ''
severity: 中危
type: ''
vendor: ''
product: gcloud
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/storage/gcloud-uniform-bucket-level-access-not-enabled.yaml
biupoc_url: https://poc.biu.life/ti/XKZsEe89W7TEa5w6rExIZltLHukwXRJzrGP-VLDowhoEh-3eCo-b_XYT0XB2Qj9VuBBc7h5F0f-XAP9gcoukFKEr6rX1KpYmTuabo4GlmYr2xRWInGQyOhgtu-UAwhMxDSoUx0ZAfDX0HQ4
references:
- https://docs.cloud.google.com/storage/docs/uniform-bucket-level-access
- https://docs.cloud.google.com/storage/docs/using-uniform-bucket-level-access
- https://oneuptime.com/blog/post/2026-02-17-how-to-enable-and-configure-uniform-bucket-level-access-in-google-cloud-storage/view
- https://aquasecurity.github.io/tfsec/v1.6.2/checks/google/storage/enable-ubla/
- https://cloud-kb.sentinelone.com/bucket-uniform-level-access-disabled
- https://www.tenable.com/audits/items/CIS_Google_Cloud_Platform_Foundation_v4.0.0_L2.audit:0fda9619063f81e8be6887facb3522f5
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/google-cloud-policies/google-cloud-storage-gcs-policies/bc-gcp-gcs-2
- https://kloudle.com/academy/how-to-enable-uniform-bucket-level-access-for-bucket-in-google-cloud-using-cli/
- https://stackoverflow.com/questions/78822767/how-to-switch-back-from-uniform-to-fine-grained-access-permissions
- https://www.reddit.com/r/googlecloud/comments/1ixef56/help_with_reverting_back_from_uniform_bucketlevel/
---

# gcloud-uniform-bucket-level-access-not-enabled: Enable Uniform Bucket-Level Access for Cloud Storage Buckets

> 数据来源：[BiuPoC](https://poc.biu.life/ti/XKZsEe89W7TEa5w6rExIZltLHukwXRJzrGP-VLDowhoEh-3eCo-b_XYT0XB2Qj9VuBBc7h5F0f-XAP9gcoukFKEr6rX1KpYmTuabo4GlmYr2xRWInGQyOhgtu-UAwhMxDSoUx0ZAfDX0HQ4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：gcloud
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that uniform bucket-level access is enabled for all your Google Cloud Storage buckets. This ensures that object access is controlled entirely through bucket-level IAM permissions, providing a consistent and secure way to manage access to bucket data.

## PoC

```yaml
id: gcloud-uniform-bucket-level-access-not-enabled

info:
  name: Enable Uniform Bucket-Level Access for Cloud Storage Buckets
  author: princechaddha
  severity: medium
  description: |
    Ensure that uniform bucket-level access is enabled for all your Google Cloud Storage buckets. This ensures that object access is controlled entirely through bucket-level IAM permissions, providing a consistent and secure way to manage access to bucket data.
  impact: |
    Without uniform bucket-level access, managing object-level permissions can lead to inconsistent and insecure access control configurations.
  remediation: |
    Enable uniform bucket-level access for your Google Cloud Storage buckets to manage permissions uniformly and improve security.
  reference:
    - https://cloud.google.com/storage/docs/uniform-bucket-level-access
  tags: cloud,devops,gcp,gcloud,google-cloud-storage,security,access-control,gcp-cloud-config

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
      gsutil uniformbucketlevelaccess get $bucketName

    matchers:
      - type: word
        words:
          - 'Enabled: False'

    extractors:
      - type: dsl
        dsl:
          - '"Uniform bucket-level access is not enabled for the bucket " + bucketName + " in project " + projectId'
# digest: 4b0a00483046022100845f2d4f9de7940afaef8f698902d248f08564b4b022415ee008cbfb9826018d022100ccf10d8da665628c3b477b8d3279d590cde4f2dc0dcb6155c5c629ace7bdb05f:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-uniform-bucket-level-access-not-enabled-enable-uniform-bucket-level-access-for-clou.yaml`](../../pocs/2025/2025_gcloud-uniform-bucket-level-access-not-enabled-enable-uniform-bucket-level-access-for-clou.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/storage/gcloud-uniform-bucket-level-access-not-enabled.yaml
- https://docs.cloud.google.com/storage/docs/uniform-bucket-level-access
- https://docs.cloud.google.com/storage/docs/using-uniform-bucket-level-access
- https://oneuptime.com/blog/post/2026-02-17-how-to-enable-and-configure-uniform-bucket-level-access-in-google-cloud-storage/view
- https://aquasecurity.github.io/tfsec/v1.6.2/checks/google/storage/enable-ubla/
- https://cloud-kb.sentinelone.com/bucket-uniform-level-access-disabled
- https://www.tenable.com/audits/items/CIS_Google_Cloud_Platform_Foundation_v4.0.0_L2.audit:0fda9619063f81e8be6887facb3522f5
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/google-cloud-policies/google-cloud-storage-gcs-policies/bc-gcp-gcs-2
- https://kloudle.com/academy/how-to-enable-uniform-bucket-level-access-for-bucket-in-google-cloud-using-cli/
- https://stackoverflow.com/questions/78822767/how-to-switch-back-from-uniform-to-fine-grained-access-permissions
- https://www.reddit.com/r/googlecloud/comments/1ixef56/help_with_reverting_back_from_uniform_bucketlevel/
