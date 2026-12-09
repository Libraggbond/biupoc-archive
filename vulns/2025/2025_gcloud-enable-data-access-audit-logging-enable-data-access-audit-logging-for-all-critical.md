---
title: 'gcloud-enable-data-access-audit-logging: Enable Data Access Audit Logging for All Critical Service APIs'
cve: ''
severity: 中危
type: ''
vendor: ''
product: gcloud enable data access audit logging
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/logging/gcloud-enable-data-access-audit-logging.yaml
biupoc_url: https://poc.biu.life/ti/zL4PNPpCrw_mTHlvu7zwvAI7gWaJ7nTZpHMGHY97M689tEYlYRsxrgS1I0QTqRt4m-m4UoneSX0MayPykBKpFQlzlBfZSUoQINOX3DlhDrLdQhV761dzs1s6l7MbFbEAMGnuQnUh-LQNKfEr
references:
- https://docs.cloud.google.com/logging/docs/audit/configure-data-access
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/CloudLogging/cloud-logging-critical-data-access.html
- https://oneuptime.com/blog/post/2026-02-17-how-to-enable-and-configure-data-access-audit-logs-in-gcp/view
- https://docs.cloud.google.com/logging/docs/audit
- https://cloud.google.com/blog/products/management-tools/best-practices-for-working-with-google-cloud-audit-logging
- https://medium.com/google-cloud/gcp-cloud-logging-how-to-enable-data-access-audit-for-selected-buckets-aaec12556486
- https://www.datadoghq.com/blog/monitoring-gcp-audit-logs/
- https://stackoverflow.com/questions/76735614/gcp-dataflow-data-access-audit-logs-how-can-i-enable-data-access-logs-for-a-da
---

# gcloud-enable-data-access-audit-logging: Enable Data Access Audit Logging for All Critical Service APIs

> 数据来源：[BiuPoC](https://poc.biu.life/ti/zL4PNPpCrw_mTHlvu7zwvAI7gWaJ7nTZpHMGHY97M689tEYlYRsxrgS1I0QTqRt4m-m4UoneSX0MayPykBKpFQlzlBfZSUoQINOX3DlhDrLdQhV761dzs1s6l7MbFbEAMGnuQnUh-LQNKfEr) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：gcloud enable data access audit logging
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that data access audit logging is enabled for all critical service APIs in your Google Cloud project for security, compliance, and troubleshooting purposes. The critical service APIs that you can enable for your GCP project include but are not limited to Identity and Access Management (IAM) API (iam.googleapis.com), Compute Engine API (compute.googleapis.com), Cloud Storage (storage-component.googleapis.com), Google Cloud Pub/Sub API (pubsub.googleapis.com), Cloud Key Management Service (KMS) API (cloudkms.googleapis.com), and Cloud Logging API (logging.googleapis.com).

## PoC

```yaml
id: gcloud-enable-data-access-audit-logging

info:
  name: Enable Data Access Audit Logging for All Critical Service APIs
  author: princechaddha
  severity: medium
  description: |
    Ensure that data access audit logging is enabled for all critical service APIs in your Google Cloud project for security, compliance, and troubleshooting purposes. The critical service APIs that you can enable for your GCP project include but are not limited to Identity and Access Management (IAM) API (iam.googleapis.com), Compute Engine API (compute.googleapis.com), Cloud Storage (storage-component.googleapis.com), Google Cloud Pub/Sub API (pubsub.googleapis.com), Cloud Key Management Service (KMS) API (cloudkms.googleapis.com), and Cloud Logging API (logging.googleapis.com).
  impact: |
    Without enabling data access audit logging, you may miss critical details for compliance, security investigations, and operational troubleshooting, exposing your environment to potential risks.
  remediation: |
    Configure the IAM policy of your Google Cloud project to include the "auditConfigs" configuration object that enables data access audit logging for all critical APIs.
  reference:
    - https://cloud.google.com/logging/docs/audit/configure-data-access
  tags: cloud,devops,gcp,gcloud,google-cloud-iam,gcp-cloud-config

flow: |
  code(1)
  for(let projectId of iterate(template.projectIds)){
    set("projectId", projectId)
    code(2)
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
      gcloud projects get-iam-policy $projectId --format=json

    matchers-condition: and
    matchers:
      - type: word
        words:
          - '"auditConfigs"'
        negative: true

      - type: word
        words:
          - '"bindings":'

    extractors:
      - type: dsl
        dsl:
          - '"Audit logging not enabled for all services in project: " + projectId'
# digest: 4a0a00473045022100a057166f9e73de31031152d25cd869bfcd9253cba0565d1b6a0e1e23188aa9e3022016f30e3e52002dc21bbf8a48b13947212421125d7583eb0616fd1c5e5a0f69fb:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-enable-data-access-audit-logging-enable-data-access-audit-logging-for-all-critical.yaml`](../../pocs/2025/2025_gcloud-enable-data-access-audit-logging-enable-data-access-audit-logging-for-all-critical.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/logging/gcloud-enable-data-access-audit-logging.yaml
- https://docs.cloud.google.com/logging/docs/audit/configure-data-access
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/CloudLogging/cloud-logging-critical-data-access.html
- https://oneuptime.com/blog/post/2026-02-17-how-to-enable-and-configure-data-access-audit-logs-in-gcp/view
- https://docs.cloud.google.com/logging/docs/audit
- https://cloud.google.com/blog/products/management-tools/best-practices-for-working-with-google-cloud-audit-logging
- https://medium.com/google-cloud/gcp-cloud-logging-how-to-enable-data-access-audit-for-selected-buckets-aaec12556486
- https://www.datadoghq.com/blog/monitoring-gcp-audit-logs/
- https://stackoverflow.com/questions/76735614/gcp-dataflow-data-access-audit-logs-how-can-i-enable-data-access-logs-for-a-da
