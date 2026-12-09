---
title: 'gcloud-pg-log-statement-flag-not-configured: Log Statement Flag Not Configured Properly for PostgreSQL Database Instances'
cve: ''
severity: 中危
type: ''
vendor: postgresql
product: gcloud pg
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/sql/gcloud-pg-log-statement-flag-not-configured.yaml
biupoc_url: https://poc.biu.life/ti/X7g_uV4I3IqPTu1kmj-o4YzZYfrSVbucgVfco7OGU1xD4Gbf8kjB7V_BauFywZK83RszLz2HJP8Nhgab-dviZLszg9UR6FOhBjbNsDr85kC9-qVbsimHLcBDSKu8dgznG3mW1wPzdIHmzrFWxVES965HbwDftNCstw
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/sql/gcloud-pg-log-statement-flag-not-configured.yaml
- https://docs.cloud.google.com/sql/docs/postgres/flags
- https://cyscale.com/cloud-security-wiki/grc-catalog/controls/gcp-log-statement-db-flag-postgresql/
- https://stackoverflow.com/questions/65291896/gcp-cloud-sql-query-logging-for-postgres
- https://stackoverflow.com/questions/72317514/how-to-enable-google-cloud-postgresql-log-statements-to-one-database-role-only
- https://guides.spectralops.io/docs/d9_gcp_log_29
- https://oneuptime.com/blog/post/2026-02-17-how-to-configure-database-flags-for-cloud-sql-postgresql-instances/view
- https://docs.datadoghq.com/security/default_rules/def-000-q5r/
- https://www.tenable.com/audits/items/CIS_Google_Cloud_Platform_v3.0.0_L2.audit:16eb58226479fdbf38c743e51c6e823c
---

# gcloud-pg-log-statement-flag-not-configured: Log Statement Flag Not Configured Properly for PostgreSQL Database Instances

> 数据来源：[BiuPoC](https://poc.biu.life/ti/X7g_uV4I3IqPTu1kmj-o4YzZYfrSVbucgVfco7OGU1xD4Gbf8kjB7V_BauFywZK83RszLz2HJP8Nhgab-dviZLszg9UR6FOhBjbNsDr85kC9-qVbsimHLcBDSKu8dgznG3mW1wPzdIHmzrFWxVES965HbwDftNCstw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：gcloud pg
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that the "log_statement" database flag configured for your Google Cloud PostgreSQL database instances has the appropriate value (logging level) in accordance with your organization's logging policy. The "log_statement" flag controls which SQL statements are logged, with valid values being: none, ddl, mod, and all.

## PoC

```yaml
id: gcloud-pg-log-statement-flag-not-configured

info:
  name: Log Statement Flag Not Configured Properly for PostgreSQL Database Instances
  author: princechaddha
  severity: medium
  description: |
    Ensure that the "log_statement" database flag configured for your Google Cloud PostgreSQL database instances has the appropriate value (logging level) in accordance with your organization's logging policy. The "log_statement" flag controls which SQL statements are logged, with valid values being: none, ddl, mod, and all.
  impact: |
    An improperly configured "log_statement" flag can result in either excessive logging, which impacts performance, or insufficient logging, which hinders troubleshooting and auditing.
  remediation: |
    Set the "log_statement" flag to the appropriate value (e.g., mod) based on your organization's logging policy to balance performance and logging requirements.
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
      gcloud sql instances describe $sqlInstance --project $projectId --format=json | jq -r '.settings.databaseFlags[]? | select(.name=="log_statement") | .value // "null"'

    matchers:
      - type: word
        words:
          - 'null'

    extractors:
      - type: dsl
        dsl:
          - '"The log_statement flag is not configured or is set to an inappropriate value for PostgreSQL instance " + sqlInstance + " in project " + projectId'
# digest: 4b0a00483046022100c3f4b8b166f8a753a7b337572a22e14613bc854d94456f126d6900eb5c8faaaf022100da9e70bcb45595b51b02e43e7dcdb1559570321389f8820317a46d334a0b7d7a:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-pg-log-statement-flag-not-configured-log-statement-flag-not-configured-properly-for.yaml`](../../pocs/2025/2025_gcloud-pg-log-statement-flag-not-configured-log-statement-flag-not-configured-properly-for.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/sql/gcloud-pg-log-statement-flag-not-configured.yaml
- https://docs.cloud.google.com/sql/docs/postgres/flags
- https://cyscale.com/cloud-security-wiki/grc-catalog/controls/gcp-log-statement-db-flag-postgresql/
- https://stackoverflow.com/questions/65291896/gcp-cloud-sql-query-logging-for-postgres
- https://stackoverflow.com/questions/72317514/how-to-enable-google-cloud-postgresql-log-statements-to-one-database-role-only
- https://guides.spectralops.io/docs/d9_gcp_log_29
- https://oneuptime.com/blog/post/2026-02-17-how-to-configure-database-flags-for-cloud-sql-postgresql-instances/view
- https://docs.datadoghq.com/security/default_rules/def-000-q5r/
- https://www.tenable.com/audits/items/CIS_Google_Cloud_Platform_v3.0.0_L2.audit:16eb58226479fdbf38c743e51c6e823c
