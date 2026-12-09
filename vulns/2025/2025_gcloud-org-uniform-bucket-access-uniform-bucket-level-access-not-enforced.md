---
title: 'gcloud-org-uniform-bucket-access: Uniform Bucket-Level Access Not Enforced'
cve: ''
severity: 中危
type: ''
vendor: ''
product: gcloud org uniform bucket access
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/resourcemanager/gcloud-org-uniform-bucket-access.yaml
biupoc_url: https://poc.biu.life/ti/hbAe7e7pvLPaPJ2XyCSDb8hZZzVdfNTY1pD8UKJQFaJszEpLPhAI3W4d3yiou0ojIhDjC5wBBq3yAq6FM8a8I3R6E0iqrJsWrfTVqqCQnGlEvLf4yA
references:
- https://docs.cloud.google.com/storage/docs/uniform-bucket-level-access
- https://docs.cloud.google.com/storage/docs/using-uniform-bucket-level-access
- https://brtkwr.com/posts/2026-04-02-gcs-uniform-bucket-access-breaks-project-owner-reads/
- https://aquasecurity.github.io/tfsec/v1.6.2/checks/google/storage/enable-ubla/
- https://www.binadox.com/blog/binadox-article-enforce-uniform-bucket-level-access-constraint/
- https://oneuptime.com/blog/post/2026-02-17-how-to-enable-and-configure-uniform-bucket-level-access-in-google-cloud-storage/view
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/google-cloud-policies/google-cloud-storage-gcs-policies/bc-gcp-gcs-2
- https://cloudanix.com/docs/gcp/audit/gcpiamcompliance/rules/enforce_uniform_bucket_level_access_at_org_level
- https://haxoris.com/haxoris-wiki/cloud-vulnerabilities/gcp/gcs-public-buckets
- https://www.tenable.com/audits/items/CIS_Google_Cloud_Platform_Foundation_v4.0.0_L2.audit:0fda9619063f81e8be6887facb3522f5
---

# gcloud-org-uniform-bucket-access: Uniform Bucket-Level Access Not Enforced

> 数据来源：[BiuPoC](https://poc.biu.life/ti/hbAe7e7pvLPaPJ2XyCSDb8hZZzVdfNTY1pD8UKJQFaJszEpLPhAI3W4d3yiou0ojIhDjC5wBBq3yAq6FM8a8I3R6E0iqrJsWrfTVqqCQnGlEvLf4yA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：gcloud org uniform bucket access
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that "Enforce uniform bucket-level access" policy is enabled for your Google Cloud Platform (GCP) organization in order to enforce uniform bucket-level access for all Google Cloud Storage buckets available in your organization. Enforcing uniform bucket-level access disables Access Control Lists (ACLs) for all Cloud Storage resources (buckets and objects) so that access is granted exclusively through Cloud IAM service.

## PoC

```yaml
id: gcloud-org-uniform-bucket-access

info:
  name: Uniform Bucket-Level Access Not Enforced
  author: princechaddha
  severity: medium
  description: |
    Ensure that "Enforce uniform bucket-level access" policy is enabled for your Google Cloud Platform (GCP) organization in order to enforce uniform bucket-level access for all Google Cloud Storage buckets available in your organization. Enforcing uniform bucket-level access disables Access Control Lists (ACLs) for all Cloud Storage resources (buckets and objects) so that access is granted exclusively through Cloud IAM service.
  impact: |
    Without enforced uniform bucket-level access, buckets may use legacy ACLs which are less secure and more complex to manage than Cloud IAM permissions, potentially leading to misconfigured access controls.
  remediation: |
    Enable the "Enforce uniform bucket-level access" policy at the organization level using the 'gcloud alpha resource-manager org-policies enable-enforce' command with the storage.uniformBucketLevelAccess constraint.
  reference:
    - https://www.trendmicro.com/cloudoneconformity/knowledge-base/gcp/ResourceManager/enforce-uniform-bucket-level-access-constraint.html
    - https://cloud.google.com/storage/docs/uniform-bucket-level-access
  tags: cloud,devops,gcp,gcloud,resourcemanager,security,storage,bucket,gcp-cloud-config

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
      gcloud alpha resource-manager org-policies describe storage.uniformBucketLevelAccess --organization=$orgId --effective --format="json(booleanPolicy)"

    matchers:
      - type: word
        words:
          - "{}"

    extractors:
      - type: dsl
        dsl:
          - '"Organization " + orgId + " has not enforced uniform bucket-level access for Cloud Storage buckets"'
# digest: 4a0a004730450220226a887a6d10ad64e45d6a72909b0fccb4bb7c08397c15b7427ae9d4dff47c7b022100e57ea92a4ed2f9691299cd42378268b5436c6cd6230069f6a67066d6b2ee14b9:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-org-uniform-bucket-access-uniform-bucket-level-access-not-enforced.yaml`](../../pocs/2025/2025_gcloud-org-uniform-bucket-access-uniform-bucket-level-access-not-enforced.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/resourcemanager/gcloud-org-uniform-bucket-access.yaml
- https://docs.cloud.google.com/storage/docs/uniform-bucket-level-access
- https://docs.cloud.google.com/storage/docs/using-uniform-bucket-level-access
- https://brtkwr.com/posts/2026-04-02-gcs-uniform-bucket-access-breaks-project-owner-reads/
- https://aquasecurity.github.io/tfsec/v1.6.2/checks/google/storage/enable-ubla/
- https://www.binadox.com/blog/binadox-article-enforce-uniform-bucket-level-access-constraint/
- https://oneuptime.com/blog/post/2026-02-17-how-to-enable-and-configure-uniform-bucket-level-access-in-google-cloud-storage/view
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/google-cloud-policies/google-cloud-storage-gcs-policies/bc-gcp-gcs-2
- https://cloudanix.com/docs/gcp/audit/gcpiamcompliance/rules/enforce_uniform_bucket_level_access_at_org_level
- https://haxoris.com/haxoris-wiki/cloud-vulnerabilities/gcp/gcs-public-buckets
- https://www.tenable.com/audits/items/CIS_Google_Cloud_Platform_Foundation_v4.0.0_L2.audit:0fda9619063f81e8be6887facb3522f5
