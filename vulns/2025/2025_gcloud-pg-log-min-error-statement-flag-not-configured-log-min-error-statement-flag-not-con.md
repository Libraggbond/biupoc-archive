---
title: 'gcloud-pg-log-min-error-statement-flag-not-configured: Log Min Error Statement Flag Not Configured Properly for PostgreSQL Instances'
cve: ''
severity: 中危
type: ''
vendor: postgresql
product: gcloud
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/sql/gcloud-pg-log-min-error-statement-flag-not-configured.yaml
biupoc_url: https://poc.biu.life/ti/G9cQ78O5X-44wPtgjzeEQCY5ZIXSc0eCQW7MFjIHvo7vlL_QBtpN4DTopOrj7RXZRwV4uCnkRGGncplmRtS4gCoWARkLJMMTUqKzxN_cS9QjCU_ojzrUF_4uroZg3vZi-DU6eb_SCH27j6Z35cpkur094M-GM2rF700z30L_4w
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/sql/gcloud-pg-log-min-error-statement-flag-not-configured.yaml
- https://docs.cloud.google.com/sql/docs/postgres/flags
- https://docs.datadoghq.com/security/default_rules/def-000-ijw/
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/google-cloud-policies/cloud-sql-policies/bc-gcp-sql-6
- https://support.icompaas.com/support/solutions/articles/62000233037-6-2-6-ensure-log-min-error-statement-database-flag-for-cloud-sql-postgresql-instance-is-set-to-err
- https://cloudanix.com/docs/gcp/audit/gcpsqlmonitoring/rules/sql_log_min_error_statement_flag
- https://cloud-kb.sentinelone.com/postgresql-undesired-error-logging-level
- https://www.tenable.com/audits/items/CIS_Google_Cloud_Platform_v2.0.0_L1.audit:93a4f81244ba46c30574b1e0416dca1b
- https://hub.prowler.com/check/cloudsql_instance_postgres_log_min_error_statement_flag
- https://avd.aquasec.com/misconfig/google/sql/postgresql-log-min-error-statement/
- https://www.postgresql.org/docs/current/runtime-config-logging.html
---

# gcloud-pg-log-min-error-statement-flag-not-configured: Log Min Error Statement Flag Not Configured Properly for PostgreSQL Instances

> 数据来源：[BiuPoC](https://poc.biu.life/ti/G9cQ78O5X-44wPtgjzeEQCY5ZIXSc0eCQW7MFjIHvo7vlL_QBtpN4DTopOrj7RXZRwV4uCnkRGGncplmRtS4gCoWARkLJMMTUqKzxN_cS9QjCU_ojzrUF_4uroZg3vZi-DU6eb_SCH27j6Z35cpkur094M-GM2rF700z30L_4w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：gcloud
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that the "log_min_error_statement" database flag configured for your Google Cloud PostgreSQL database instances has the appropriate severity level in accordance with your organization's logging policy. The "log_min_error_statement" flag defines the minimum severity level for error statements to be logged. Valid levels include DEBUG5, DEBUG4, DEBUG3, DEBUG2, DEBUG1, INFO, NOTICE, WARNING, ERROR, LOG, FATAL, and PANIC.

## PoC

```yaml
id: gcloud-pg-log-min-error-statement-flag-not-configured

info:
  name: Log Min Error Statement Flag Not Configured Properly for PostgreSQL Instances
  author: princechaddha
  severity: medium
  description: |
    Ensure that the "log_min_error_statement" database flag configured for your Google Cloud PostgreSQL database instances has the appropriate severity level in accordance with your organization's logging policy. The "log_min_error_statement" flag defines the minimum severity level for error statements to be logged. Valid levels include DEBUG5, DEBUG4, DEBUG3, DEBUG2, DEBUG1, INFO, NOTICE, WARNING, ERROR, LOG, FATAL, and PANIC.
  impact: |
    An improperly configured "log_min_error_statement" flag can result in insufficient error logging, making it difficult to troubleshoot or audit issues, or excessive logging, which can impact performance and increase storage costs.
  remediation: |
    Set the "log_min_error_statement" flag to the appropriate severity level (e.g., FATAL) as per your organization's logging policy to balance logging effectiveness and performance.
  reference:
    - https://cloud.google.com/sql/docs/postgres/flags
  tags: cloud,devops,gcp,gcloud,google-cloud-sql,postgresql,logging,gcp-cloud-config

flow: |
  code(1)
  for(let projectId of iterate(template.projectIds)){
    set("projectId", projectId)
    code(2)
    for(let sqlInstance of iterate(template.sqlInstances)){
      set("sqlInstance", sqlInstance)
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
      gcloud sql instances list --project $projectId --filter=DATABASE_VERSION:POSTGRES* --format="json(name)"

    extractors:
      - type: json
        name: sqlInstances
        internal: true
        json:
          - '.[].name'

  - engine:
      - sh
      - bash
    source: |
      gcloud sql instances describe $sqlInstance --project $projectId --format=json | jq -r '.settings.databaseFlags[]? | select(.name=="log_min_error_statement") | .value // "null"'

    matchers:
      - type: word
        words:
          - 'null'

    extractors:
      - type: dsl
        dsl:
          - '"The log_min_error_statement flag is not configured properly or is set to an inappropriate value for PostgreSQL instance " + sqlInstance + " in project " + projectId'
# digest: 4b0a00483046022100fb287709890643a89c315e43e1f17ecc3950ba1c8957d7be8a4f69cd27467253022100d00d5d0a526c9610f45d10183e491fe3e103c873f4e34c4847178f08485fb268:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-pg-log-min-error-statement-flag-not-configured-log-min-error-statement-flag-not-con.yaml`](../../pocs/2025/2025_gcloud-pg-log-min-error-statement-flag-not-configured-log-min-error-statement-flag-not-con.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/sql/gcloud-pg-log-min-error-statement-flag-not-configured.yaml
- https://docs.cloud.google.com/sql/docs/postgres/flags
- https://docs.datadoghq.com/security/default_rules/def-000-ijw/
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/google-cloud-policies/cloud-sql-policies/bc-gcp-sql-6
- https://support.icompaas.com/support/solutions/articles/62000233037-6-2-6-ensure-log-min-error-statement-database-flag-for-cloud-sql-postgresql-instance-is-set-to-err
- https://cloudanix.com/docs/gcp/audit/gcpsqlmonitoring/rules/sql_log_min_error_statement_flag
- https://cloud-kb.sentinelone.com/postgresql-undesired-error-logging-level
- https://www.tenable.com/audits/items/CIS_Google_Cloud_Platform_v2.0.0_L1.audit:93a4f81244ba46c30574b1e0416dca1b
- https://hub.prowler.com/check/cloudsql_instance_postgres_log_min_error_statement_flag
- https://avd.aquasec.com/misconfig/google/sql/postgresql-log-min-error-statement/
- https://www.postgresql.org/docs/current/runtime-config-logging.html
