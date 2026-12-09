---
title: 'gcloud-publicly-accessible-storage-buckets: Check for Publicly Accessible Cloud Storage Buckets'
cve: ''
severity: 高危
type: ''
vendor: ''
product: gcloud
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/storage/gcloud-publicly-accessible-storage-buckets.yaml
biupoc_url: https://poc.biu.life/ti/kkaktdaYNA04H6U6EwwrCAhT2DPuJ6hFcxXH4I8aspAWI8evWYRC5x5Iqq23GQqHI2Ru5zZtl-mMYL9v9b8llcnN36OdsXIKZL_XBs5IO5KaG0Ze6rZ2Lh8wrfihZfwMXQ
references:
- https://projectdiscovery.io/blog/gcp-cloud-configuration-review-templates-nuclei-templates-v10-2-0
- https://docs.cloud.google.com/storage/docs/public-access-prevention
- https://hub.prowler.com/check/cloudstorage_bucket_public_access
- https://docs.cloud.google.com/storage/docs/access-control/making-data-public
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/google-cloud-policies/google-cloud-general-policies/bc-google-cloud-114
- https://research.splunk.com/cloud/f6ea3466-d6bb-11ea-87d0-0242ac130003/
- https://stackoverflow.com/questions/69909270/how-to-list-all-publicly-accessible-gcp-resources
- https://haxoris.com/haxoris-wiki/cloud-vulnerabilities/gcp/gcs-public-buckets
- https://infosecwriteups.com/gcp-inspector-auditing-publicly-exposed-gcp-bucket-ac6cad55618c
- https://stackql.io/blog/preventing-public-access-for-gcs-buckets
---

# gcloud-publicly-accessible-storage-buckets: Check for Publicly Accessible Cloud Storage Buckets

> 数据来源：[BiuPoC](https://poc.biu.life/ti/kkaktdaYNA04H6U6EwwrCAhT2DPuJ6hFcxXH4I8aspAWI8evWYRC5x5Iqq23GQqHI2Ru5zZtl-mMYL9v9b8llcnN36OdsXIKZL_XBs5IO5KaG0Ze6rZ2Lh8wrfihZfwMXQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：gcloud
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that the IAM policy associated with your Google Cloud Storage buckets is restricting anonymous and/or public access. The IAM policy should not include bindings for "allUsers" or "allAuthenticatedUsers" to prevent unauthorized access to sensitive data.

## PoC

```yaml
id: gcloud-publicly-accessible-storage-buckets

info:
  name: Check for Publicly Accessible Cloud Storage Buckets
  author: princechaddha
  severity: high
  description: |
    Ensure that the IAM policy associated with your Google Cloud Storage buckets is restricting anonymous and/or public access. The IAM policy should not include bindings for "allUsers" or "allAuthenticatedUsers" to prevent unauthorized access to sensitive data.
  impact: |
    Publicly accessible Cloud Storage buckets can lead to unauthorized access and potential data breaches, exposing sensitive information to the Internet.
  remediation: |
    Update the IAM policy of your Google Cloud Storage buckets to remove bindings for "allUsers" and "allAuthenticatedUsers" members, restricting access to authorized users only.
  reference:
    - https://cloud.google.com/storage/docs/access-control/iam
  tags: cloud,devops,gcp,gcloud,google-cloud-storage,iam,security,public-access,gcp-cloud-config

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
      gsutil iam get $bucketName --format=json | jq -r '.bindings[].members[]? // "null"'

    matchers:
      - type: word
        words:
          - 'allUsers'
          - 'allAuthenticatedUsers'
        condition: or

    extractors:
      - type: dsl
        dsl:
          - '"The bucket " + bucketName + " in project " + projectId + " is publicly accessible because it includes \"allUsers\" or \"allAuthenticatedUsers\" in its IAM policy."'
# digest: 4a0a00473045022100ca343efb1fdb4637265347cdbfe3addcca0e190c2380f1bd0036f03a5c92f44302205d1f5bf2a77c7c47f0c885372be462ab5016675157d11cc7668801b97d740778:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-publicly-accessible-storage-buckets-check-for-publicly-accessible-cloud-storage-buc.yaml`](../../pocs/2025/2025_gcloud-publicly-accessible-storage-buckets-check-for-publicly-accessible-cloud-storage-buc.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/storage/gcloud-publicly-accessible-storage-buckets.yaml
- https://projectdiscovery.io/blog/gcp-cloud-configuration-review-templates-nuclei-templates-v10-2-0
- https://docs.cloud.google.com/storage/docs/public-access-prevention
- https://hub.prowler.com/check/cloudstorage_bucket_public_access
- https://docs.cloud.google.com/storage/docs/access-control/making-data-public
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/google-cloud-policies/google-cloud-general-policies/bc-google-cloud-114
- https://research.splunk.com/cloud/f6ea3466-d6bb-11ea-87d0-0242ac130003/
- https://stackoverflow.com/questions/69909270/how-to-list-all-publicly-accessible-gcp-resources
- https://haxoris.com/haxoris-wiki/cloud-vulnerabilities/gcp/gcs-public-buckets
- https://infosecwriteups.com/gcp-inspector-auditing-publicly-exposed-gcp-bucket-ac6cad55618c
- https://stackql.io/blog/preventing-public-access-for-gcs-buckets
