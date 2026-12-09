---
title: 'gcloud-storage-logs-not-enabled: Enable Usage and Storage Logs for Cloud Storage Buckets'
cve: ''
severity: 中危
type: ''
vendor: ''
product: gcloud-storage
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/storage/gcloud-storage-logs-not-enabled.yaml
biupoc_url: https://poc.biu.life/ti/yrCiIoEfzxOihxNTrhIj8e2IrgmVn9HbCxkk9NEGrnR7xyDel6mY6LET9Z0yjRq3lr_bCHVUBVU8Qutvtir3T9vrsIP54Fm2kY_hrME16ZupB4PrqllOQeTKsJKW
references:
- https://docs.cloud.google.com/storage/docs/access-logs
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/CloudStorage/enable-usage-and-storage-logs.html
- https://www.binadox.com/blog/binadox-article-enable-usage-and-storage-logs/
- https://docs.datadoghq.com/security/code_security/iac_security/iac_rules/terraform/gcp/cloud_storage_bucket_logging_not_enabled/
- https://github.com/hashicorp/policy-library-gcp-storage-terraform/blob/main/docs/policies/bucket-logging-is-enabled.md
- https://stackql.io/blog/enable-google-cloud-storage-logging
- https://orca.security/resources/blog/storage-bucket-logging-is-disabled/
---

# gcloud-storage-logs-not-enabled: Enable Usage and Storage Logs for Cloud Storage Buckets

> 数据来源：[BiuPoC](https://poc.biu.life/ti/yrCiIoEfzxOihxNTrhIj8e2IrgmVn9HbCxkk9NEGrnR7xyDel6mY6LET9Z0yjRq3lr_bCHVUBVU8Qutvtir3T9vrsIP54Fm2kY_hrME16ZupB4PrqllOQeTKsJKW) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：gcloud-storage
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that usage and storage logs are enabled for your Google Cloud Storage buckets to monitor activity, track costs, detect suspicious behavior, and ensure compliance with security and audit requirements.

## PoC

```yaml
id: gcloud-storage-logs-not-enabled

info:
  name: Enable Usage and Storage Logs for Cloud Storage Buckets
  author: princechaddha
  severity: medium
  description: |
    Ensure that usage and storage logs are enabled for your Google Cloud Storage buckets to monitor activity, track costs, detect suspicious behavior, and ensure compliance with security and audit requirements.
  impact: |
    Without usage and storage logs, it is challenging to monitor access patterns, detect anomalies, and ensure compliance with organizational policies and security standards.
  remediation: |
    Enable usage and storage logs for your Google Cloud Storage buckets to gain visibility into bucket activity and ensure audit compliance.
  reference:
    - https://cloud.google.com/storage/docs/access-logs
  tags: cloud,devops,gcp,gcloud,google-cloud-storage,logging,security,gcp-cloud-config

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
      gcloud storage buckets describe gs://$bucketName --format="json(logging_config)" | jq -r '. // "null"'

    matchers:
      - type: word
        words:
          - 'null'

    extractors:
      - type: dsl
        dsl:
          - '"Usage and storage logs are not enabled for the bucket " + bucketName + " in project " + projectId'
# digest: 4a0a00473045022100d61a117a25037dacaf959704978b64c51c11b3427a2d69317d4d9898d1f6994c0220338a8a8064b4bacc2ee1b727da99c426b1bb78ca31987ad56cff652919df95c4:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-storage-logs-not-enabled-enable-usage-and-storage-logs-for-cloud-storage-buckets.yaml`](../../pocs/2025/2025_gcloud-storage-logs-not-enabled-enable-usage-and-storage-logs-for-cloud-storage-buckets.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/storage/gcloud-storage-logs-not-enabled.yaml
- https://docs.cloud.google.com/storage/docs/access-logs
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/CloudStorage/enable-usage-and-storage-logs.html
- https://www.binadox.com/blog/binadox-article-enable-usage-and-storage-logs/
- https://docs.datadoghq.com/security/code_security/iac_security/iac_rules/terraform/gcp/cloud_storage_bucket_logging_not_enabled/
- https://github.com/hashicorp/policy-library-gcp-storage-terraform/blob/main/docs/policies/bucket-logging-is-enabled.md
- https://stackql.io/blog/enable-google-cloud-storage-logging
- https://orca.security/resources/blog/storage-bucket-logging-is-disabled/
