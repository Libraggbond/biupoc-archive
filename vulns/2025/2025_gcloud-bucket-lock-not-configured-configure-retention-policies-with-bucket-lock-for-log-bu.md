---
title: 'gcloud-bucket-lock-not-configured: Configure Retention Policies with Bucket Lock for Log Buckets'
cve: ''
severity: 中危
type: ''
vendor: ''
product: Google Cloud Storage
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/storage/gcloud-bucket-lock-not-configured.yaml
biupoc_url: https://poc.biu.life/ti/3BgGJiU__zmFzbTsdfV8CBdaR-BIFHtphdRMySwY2bVm6MFl0zyEWdg1tcNau4N0X5Huq9toc39718dBUJ9k3F25NbkERruZYPhbB7POxG3dEGiky7AHYQVBir77vkrKV8al0Q-O
references:
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/google-cloud-policies/logging-policies-1/ensure-that-retention-policies-on-log-buckets-are-configured-using-bucket-lock
- https://docs.cloud.google.com/storage/docs/using-bucket-lock
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/CloudLogging/retention-policies-with-bucket-lock.html
- https://docs.cloud.google.com/storage/docs/bucket-lock
- https://www.binadox.com/blog/binadox-article-retention-policies-with-bucket-lock/
- https://docs.datadoghq.com/security/default_rules/def-000-x8l/
- https://guides.spectralops.io/docs/d9_gcp_ope_03
---

# gcloud-bucket-lock-not-configured: Configure Retention Policies with Bucket Lock for Log Buckets

> 数据来源：[BiuPoC](https://poc.biu.life/ti/3BgGJiU__zmFzbTsdfV8CBdaR-BIFHtphdRMySwY2bVm6MFl0zyEWdg1tcNau4N0X5Huq9toc39718dBUJ9k3F25NbkERruZYPhbB7POxG3dEGiky7AHYQVBir77vkrKV8al0Q-O) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Google Cloud Storage
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that all retention policies attached to your Google Cloud log sink buckets are configured with the Bucket Lock feature. This prevents logging data from being overwritten or deleted and ensures compliance with data retention policies by locking the retention configuration.

## PoC

```yaml
id: gcloud-bucket-lock-not-configured

info:
  name: Configure Retention Policies with Bucket Lock for Log Buckets
  author: princechaddha
  severity: medium
  description: |
    Ensure that all retention policies attached to your Google Cloud log sink buckets are configured with the Bucket Lock feature. This prevents logging data from being overwritten or deleted and ensures compliance with data retention policies by locking the retention configuration.
  impact: |
    Without the Bucket Lock feature, retention policies can be modified or removed, potentially leading to accidental or unauthorized deletion of critical logging data.
  remediation: |
    Enable Bucket Lock on your Google Cloud log sink buckets to enforce retention policies and prevent changes to the data retention duration.
  reference:
    - https://cloud.google.com/storage/docs/bucket-lock
  tags: cloud,devops,gcp,gcloud,google-cloud-logging,retention,bucket-lock,security,gcp-cloud-config

flow: |
  code(1)
  for(let projectId of iterate(template.projectIds)){
    set("projectId", projectId)
    code(2)
    for(let sink of iterate(template.sinks)){
      sink = JSON.parse(sink);
      set("bucketName", sink.name)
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
      gcloud logging sinks list --project=$projectId --format="json(name,destination)"

    extractors:
      - type: json
        name: sinks
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
      gsutil retention get gs://$bucketName

    matchers:
      - type: word
        words:
          - 'no Retention Policy'

    extractors:
      - type: dsl
        dsl:
          - '"The bucket " + bucketName + " in project " + projectId + " does not have a configured retention policy with Bucket Lock."'
# digest: 490a00463044022043b403b27d08ff7acebd5c37a0e40bf1e3b9e07b1e8eff442300d5720f71f16d0220594099820f1f08a2656908dd45017f34958112ee9f5aea1b3a1ae76baf2fef0b:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-bucket-lock-not-configured-configure-retention-policies-with-bucket-lock-for-log-bu.yaml`](../../pocs/2025/2025_gcloud-bucket-lock-not-configured-configure-retention-policies-with-bucket-lock-for-log-bu.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/storage/gcloud-bucket-lock-not-configured.yaml
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/google-cloud-policies/logging-policies-1/ensure-that-retention-policies-on-log-buckets-are-configured-using-bucket-lock
- https://docs.cloud.google.com/storage/docs/using-bucket-lock
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/CloudLogging/retention-policies-with-bucket-lock.html
- https://docs.cloud.google.com/storage/docs/bucket-lock
- https://www.binadox.com/blog/binadox-article-retention-policies-with-bucket-lock/
- https://docs.datadoghq.com/security/default_rules/def-000-x8l/
- https://guides.spectralops.io/docs/d9_gcp_ope_03
