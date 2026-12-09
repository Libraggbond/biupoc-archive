---
title: 'gcloud-data-access-audit-logs-not-enabled: Enable Data Access Audit Logs for Cloud Storage'
cve: ''
severity: 中危
type: ''
vendor: ''
product: gcloud data access audit logs not enabled
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/storage/gcloud-data-access-audit-logs-not-enabled.yaml
biupoc_url: https://poc.biu.life/ti/76q7RUPQm_SvaKM1ak6cbvMWCsA1IhPEzBob26KT__B4CbCYl98Z5lLxQhFRJL56fQrhEein79k61vPQCbTUflOjUN3-puI0lDxC2N141-mPjtoVSAHeRFyvhnHUGGnmObC6-Q
references:
- https://docs.cloud.google.com/logging/docs/audit/configure-data-access
- https://medium.com/google-cloud/gcp-cloud-logging-how-to-enable-data-access-audit-for-selected-buckets-aaec12556486
- https://oneuptime.com/blog/post/2026-02-17-how-to-enable-and-configure-data-access-audit-logs-in-gcp/view
- https://hub.prowler.com/check/cloudstorage_audit_logs_enabled
- https://cloud.google.com/logging/docs/audit
- https://www.tenable.com/audits/items/CIS_Google_Cloud_Platform_v2.0.0_L1.audit:05f7c32acf236d757568c1d8944ac9b7
- https://www.binadox.com/blog/binadox-article-cloud-logging-critical-data-access/
- https://thagomizer.com/blog/2017/12/27/gcp-audit-logs.html
---

# gcloud-data-access-audit-logs-not-enabled: Enable Data Access Audit Logs for Cloud Storage

> 数据来源：[BiuPoC](https://poc.biu.life/ti/76q7RUPQm_SvaKM1ak6cbvMWCsA1IhPEzBob26KT__B4CbCYl98Z5lLxQhFRJL56fQrhEein79k61vPQCbTUflOjUN3-puI0lDxC2N141-mPjtoVSAHeRFyvhnHUGGnmObC6-Q) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：gcloud data access audit logs not enabled
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that Data Access audit logs are enabled for your Google Cloud Storage buckets and objects to track read, write, and admin operations. Data Access audit logs provide insights into resource usage and help ensure security, compliance, and effective troubleshooting.

## PoC

```yaml
id: gcloud-data-access-audit-logs-not-enabled

info:
  name: Enable Data Access Audit Logs for Cloud Storage
  author: princechaddha
  severity: medium
  description: |
    Ensure that Data Access audit logs are enabled for your Google Cloud Storage buckets and objects to track read, write, and admin operations. Data Access audit logs provide insights into resource usage and help ensure security, compliance, and effective troubleshooting.
  impact: |
    Without Data Access audit logs, tracking operations on storage resources becomes difficult, increasing the risk of undetected unauthorized access or non-compliance with security policies.
  remediation: |
    Enable Data Access audit logs for the "storage.googleapis.com" service in your project to monitor all read, write, and admin activities on Cloud Storage resources.
  reference:
    - https://cloud.google.com/logging/docs/audit
  tags: cloud,devops,gcp,gcloud,google-cloud-storage,audit-logs,security,gcp-cloud-config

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
      gcloud projects get-iam-policy $projectId --format="json(auditConfigs)" | jq -r '.auditConfigs[]?.auditLogConfigs[]?.logType // "null"'

    matchers:
      - type: word
        words:
          - 'ADMIN_READ'
          - 'DATA_READ'
          - 'DATA_WRITE'
        condition: and

      - type: word
        words:
          - '"service": "allServices"'
        negative: true

    extractors:
      - type: dsl
        dsl:
          - '"Data Access audit logs are not enabled for the \"storage.googleapis.com\" service in project " + projectId'
# digest: 490a0046304402206d69add12a60408b0148fe42577cdb782dcbf96c8c75e0dc93363980e972388b022055d8bfacf38393e30c78693422ed7cec11557e02994e8f957c541c3e9b93ec75:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-data-access-audit-logs-not-enabled-enable-data-access-audit-logs-for-cloud-storage.yaml`](../../pocs/2025/2025_gcloud-data-access-audit-logs-not-enabled-enable-data-access-audit-logs-for-cloud-storage.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/storage/gcloud-data-access-audit-logs-not-enabled.yaml
- https://docs.cloud.google.com/logging/docs/audit/configure-data-access
- https://medium.com/google-cloud/gcp-cloud-logging-how-to-enable-data-access-audit-for-selected-buckets-aaec12556486
- https://oneuptime.com/blog/post/2026-02-17-how-to-enable-and-configure-data-access-audit-logs-in-gcp/view
- https://hub.prowler.com/check/cloudstorage_audit_logs_enabled
- https://cloud.google.com/logging/docs/audit
- https://www.tenable.com/audits/items/CIS_Google_Cloud_Platform_v2.0.0_L1.audit:05f7c32acf236d757568c1d8944ac9b7
- https://www.binadox.com/blog/binadox-article-cloud-logging-critical-data-access/
- https://thagomizer.com/blog/2017/12/27/gcp-audit-logs.html
