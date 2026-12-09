---
title: 'gcloud-logging-sink-not-configured: Export All Log Entries Using Sinks Not Configured'
cve: ''
severity: 中危
type: ''
vendor: ''
product: gcloud
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/logging/gcloud-logging-sink-not-configured.yaml
biupoc_url: https://poc.biu.life/ti/6exBywyfjP1aFF10AKm19dtfA73Isrw33xcSuFLO8nnQRfVUvSBXtJbyw7Vp4Gv-1p6q79eolbTRTUY_Zrk0_g_uVxjBnt8ozbMHXGhfkUHugBjASWG8CLpYITA0Y859iqNf
references:
- https://www.tenable.com/audits/items/CIS_Google_Cloud_Platform_v1.2.0_L1.audit:1b2478a9f5e44d21da2fdad955a0fcde
- https://support.icompaas.com/support/solutions/articles/62000232947-2-2-ensure-that-sinks-are-configured-for-all-log-entries-automated-
- https://docs.datadoghq.com/security/default_rules/def-000-isv/
- https://docs.cloud.google.com/logging/docs/export/configure_export_v2
- https://cloud.google.com/logging/docs/export/aggregated_sinks
- https://www.reddit.com/r/googlecloud/comments/1e42o63/troubleshooting_log_sink_configuration_in_gcp/
- https://stackoverflow.com/questions/63682859/gcp-logging-sink-not-exporting
- https://oneuptime.com/blog/post/2026-02-17-how-to-set-up-log-sinks-to-export-logs-to-cloud-storage-for-long-term-archival/view
- https://docs.cloud.google.com/logging/docs/export/troubleshoot
- https://cloud.google.com/blog/products/management-tools/best-practices-for-working-with-google-cloud-audit-logging
---

# gcloud-logging-sink-not-configured: Export All Log Entries Using Sinks Not Configured

> 数据来源：[BiuPoC](https://poc.biu.life/ti/6exBywyfjP1aFF10AKm19dtfA73Isrw33xcSuFLO8nnQRfVUvSBXtJbyw7Vp4Gv-1p6q79eolbTRTUY_Zrk0_g_uVxjBnt8ozbMHXGhfkUHugBjASWG8CLpYITA0Y859iqNf) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：gcloud
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure there is at least one sink used to export copies of all the log entries available within your Google Cloud Platform (GCP) project. A sink is an object created to hold a log query and a destination. You can export logs by creating one or more log sinks that include a log query and an export destination. As Google Cloud Logging service receives new log entries, they are compared against each sink. If a log entry matches a sink object query, then a copy of the log entry is written to the sink's export destination.

## PoC

```yaml
id: gcloud-logging-sink-not-configured

info:
  name: Export All Log Entries Using Sinks Not Configured
  author: princechaddha
  severity: medium
  description: |
    Ensure there is at least one sink used to export copies of all the log entries available within your Google Cloud Platform (GCP) project. A sink is an object created to hold a log query and a destination. You can export logs by creating one or more log sinks that include a log query and an export destination. As Google Cloud Logging service receives new log entries, they are compared against each sink. If a log entry matches a sink object query, then a copy of the log entry is written to the sink's export destination.
  impact: |
    If no sinks are configured to export all log entries, critical log data might be lost or inaccessible for analysis, leading to potential security risks and compliance violations.
  remediation: |
    Create a log sink with a blank filter to export all log entries within the project. Ensure the export destination aligns with your organizational logging strategy.
  reference:
    - https://cloud.google.com/logging/docs/export/configure_export_v2
  tags: cloud,devops,gcp,gcloud,google-cloud-logging,gcp-cloud-config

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
      gcloud logging sinks list --project=$projectId --format="json(name,filter)"

    matchers:
      - type: word
        words:
          - '"filter": ""'

    extractors:
      - type: dsl
        dsl:
          - '"No log sinks configured to export all entries in project: " + projectId'
# digest: 4a0a00473045022100e398e18aee7b8ad0d1bb5308a79056388c05c2f47effd6bc64e929d8fdf1c158022022870b3f2c9bb9920455b48426e5f08b8de39d3b0a8fad6cb207c61993570d5c:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-logging-sink-not-configured-export-all-log-entries-using-sinks-not-configured.yaml`](../../pocs/2025/2025_gcloud-logging-sink-not-configured-export-all-log-entries-using-sinks-not-configured.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/logging/gcloud-logging-sink-not-configured.yaml
- https://www.tenable.com/audits/items/CIS_Google_Cloud_Platform_v1.2.0_L1.audit:1b2478a9f5e44d21da2fdad955a0fcde
- https://support.icompaas.com/support/solutions/articles/62000232947-2-2-ensure-that-sinks-are-configured-for-all-log-entries-automated-
- https://docs.datadoghq.com/security/default_rules/def-000-isv/
- https://docs.cloud.google.com/logging/docs/export/configure_export_v2
- https://cloud.google.com/logging/docs/export/aggregated_sinks
- https://www.reddit.com/r/googlecloud/comments/1e42o63/troubleshooting_log_sink_configuration_in_gcp/
- https://stackoverflow.com/questions/63682859/gcp-logging-sink-not-exporting
- https://oneuptime.com/blog/post/2026-02-17-how-to-set-up-log-sinks-to-export-logs-to-cloud-storage-for-long-term-archival/view
- https://docs.cloud.google.com/logging/docs/export/troubleshoot
- https://cloud.google.com/blog/products/management-tools/best-practices-for-working-with-google-cloud-audit-logging
