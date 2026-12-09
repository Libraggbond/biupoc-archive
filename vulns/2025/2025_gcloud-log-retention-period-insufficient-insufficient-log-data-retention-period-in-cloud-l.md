---
title: 'gcloud-log-retention-period-insufficient: Insufficient Log Data Retention Period in Cloud Logging Buckets'
cve: ''
severity: 高危
type: ''
vendor: ''
product: gcloud log retention period
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/logging/gcloud-log-retention-period-insufficient.yaml
biupoc_url: https://poc.biu.life/ti/clHo3kJ3-ngzXMwKS2UW2BpCgXN9uyfpuKZqwnvSfDFvOL0kfcWdXWtw93SSl9wyP7p0FYR9ZCixqJlhgkrn3h_GJV2zNn-7nwy2Ct4eNvQWACfmQCEdC9xv41qRNgElmlYypwjL3p0Jow
references:
- https://www.binadox.com/blog/binadox-article-logging-bucket-sufficient-retention-period/
- https://oneuptime.com/blog/post/2026-02-17-how-to-set-up-log-retention-policies-for-different-log-buckets-in-cloud-logging/view
- https://docs.cloud.google.com/logging/docs/buckets
- https://stackoverflow.com/questions/77492938/how-can-i-configure-the-lifecycle-management-for-automatic-deletion-of-logs-in-g
- https://medium.com/@bigface00/budget-friendly-techniques-for-long-term-log-storage-in-google-cloud-42cfbb893215
- https://www.doit.com/blog/increase-log-retention-using-google-cloud-logging-cli
- https://cloud.google.com/blog/products/operations/keep-your-logs-data-compliant-with-regional-log-buckets
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/google-cloud-policies/logging-policies-1/ensure-that-retention-policies-on-log-buckets-are-configured-using-bucket-lock
- https://docs.cloud.google.com/logging/quotas
- https://nuclei-templates.com/vulnerability/dast/
---

# gcloud-log-retention-period-insufficient: Insufficient Log Data Retention Period in Cloud Logging Buckets

> 数据来源：[BiuPoC](https://poc.biu.life/ti/clHo3kJ3-ngzXMwKS2UW2BpCgXN9uyfpuKZqwnvSfDFvOL0kfcWdXWtw93SSl9wyP7p0FYR9ZCixqJlhgkrn3h_GJV2zNn-7nwy2Ct4eNvQWACfmQCEdC9xv41qRNgElmlYypwjL3p0Jow) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：gcloud log retention period
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

For security, reliability, and compliance purposes, ensure that your Cloud Logging buckets are configured with a data retention period of 365 days or more. A Cloud Logging bucket is a container that stores log data from cloud services such as Compute Engine and App Engine. The retention period represents the number of days to retain log data for a user-defined log bucket and also for the _Default log bucket.

## PoC

```yaml
id: gcloud-log-retention-period-insufficient

info:
  name: Insufficient Log Data Retention Period in Cloud Logging Buckets
  author: princechaddha
  severity: high
  description: |
    For security, reliability, and compliance purposes, ensure that your Cloud Logging buckets are configured with a data retention period of 365 days or more. A Cloud Logging bucket is a container that stores log data from cloud services such as Compute Engine and App Engine. The retention period represents the number of days to retain log data for a user-defined log bucket and also for the _Default log bucket.
  impact: |
    Configuring a log retention period of less than 365 days can lead to potential data loss, hinder forensic investigations, and result in non-compliance with data retention policies.
  remediation: |
    Update the retention period for your Cloud Logging buckets to 365 days or more using the Google Cloud CLI or the Console to ensure compliance with best practices.
  reference:
    - https://cloud.google.com/logging/docs/export/configure_storage
  tags: cloud,devops,gcp,gcloud,google-cloud-logging,gcp-cloud-config

flow: |
  code(1)
  for(let projectId of iterate(template.projectIds)){
    set("projectId", projectId)
    code(2)
    for(let bucket of iterate(template.buckets)){
      set("bucket", bucket);
      code(3)
      set("retentionDays", template.retentionDays);
      javascript(1)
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
      gcloud logging buckets list --project=$projectId --format="json(name.basename())"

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
      gcloud logging buckets describe $bucket --project=$projectId --location=global --format="json(retentionDays)"

    extractors:
      - type: json
        name: retentionDays
        internal: true
        json:
          - '.retentionDays'

javascript:
  - code: |
        let retentionDays = template.retentionDays
        if (retentionDays < 365) {
          let result = `Bucket '${template.bucket}' in project '${template.projectId}' has insufficient log retention period (${retentionDays} days).`;
          Export(result);
        }

    extractors:
      - type: dsl
        dsl:
          - response
# digest: 490a0046304402203da4175f98f7d5637754b6d79d5ad69474d6363977173ea9afbf41d644f521130220597f527d2d641ebae8a95f9b5b207a2ecce063599e5e3547468934e3f100635c:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-log-retention-period-insufficient-insufficient-log-data-retention-period-in-cloud-l.yaml`](../../pocs/2025/2025_gcloud-log-retention-period-insufficient-insufficient-log-data-retention-period-in-cloud-l.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/logging/gcloud-log-retention-period-insufficient.yaml
- https://www.binadox.com/blog/binadox-article-logging-bucket-sufficient-retention-period/
- https://oneuptime.com/blog/post/2026-02-17-how-to-set-up-log-retention-policies-for-different-log-buckets-in-cloud-logging/view
- https://docs.cloud.google.com/logging/docs/buckets
- https://stackoverflow.com/questions/77492938/how-can-i-configure-the-lifecycle-management-for-automatic-deletion-of-logs-in-g
- https://medium.com/@bigface00/budget-friendly-techniques-for-long-term-log-storage-in-google-cloud-42cfbb893215
- https://www.doit.com/blog/increase-log-retention-using-google-cloud-logging-cli
- https://cloud.google.com/blog/products/operations/keep-your-logs-data-compliant-with-regional-log-buckets
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/google-cloud-policies/logging-policies-1/ensure-that-retention-policies-on-log-buckets-are-configured-using-bucket-lock
- https://docs.cloud.google.com/logging/quotas
- https://nuclei-templates.com/vulnerability/dast/
