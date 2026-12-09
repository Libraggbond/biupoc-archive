---
title: 'gcloud-pg-log-min-duration-statement-enabled: Log Min Duration Statement Enabled in PostgreSQL Database Instances'
cve: ''
severity: 中危
type: ''
vendor: postgresql
product: gcloud-pg
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/sql/gcloud-pg-log-min-duration-statement-enabled.yaml
biupoc_url: https://poc.biu.life/ti/kFXp8fagnUCrKIzvPeWnCludAZwA5IS190uZw1Cd5ZtRsUbIJZZmJp2-XwY3xVbbXBU1_obQEuLbvoF6Y0pcznnoZWP4RPe-8Y9Vczrelrfa1nf2IqsuA3UfXNlsJZU6zT4-5CJJeiKZ3Lj0bzJ0ERE
references:
- https://cloud-kb.sentinelone.com/migration/postgresql-min-duration-logs-enabled
- https://stackoverflow.com/questions/50138337/logging-slow-queries-on-google-cloud-sql-postgresql-instances
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/CloudSQL/disable-log-min-duration-statement-flag.html
- https://docs.cloud.google.com/sql/docs/postgres/flags
- https://docs.cloud.google.com/sql/docs/postgres/logging
- https://cloudanix.com/docs/gcp/audit/gcpsqlmonitoring/rules/sql_log_min_duration_statement_flag
- https://www.tenable.com/audits/items/CIS_Google_Cloud_Platform_v1.3.0_L1.audit:6a69832eeeffca4310d16beb0609f840
- https://groups.google.com/g/google-cloud-sql-discuss/c/0D5bfKrqJxA
- https://postgresqlco.nf/doc/en/param/log_min_duration_statement/
- https://hub.steampipe.io/plugins/turbot/gcp/queries/sql/sql_instance_postgresql_log_min_duration_statement_database_flag_disabled
---

# gcloud-pg-log-min-duration-statement-enabled: Log Min Duration Statement Enabled in PostgreSQL Database Instances

> 数据来源：[BiuPoC](https://poc.biu.life/ti/kFXp8fagnUCrKIzvPeWnCludAZwA5IS190uZw1Cd5ZtRsUbIJZZmJp2-XwY3xVbbXBU1_obQEuLbvoF6Y0pcznnoZWP4RPe-8Y9Vczrelrfa1nf2IqsuA3UfXNlsJZU6zT4-5CJJeiKZ3Lj0bzJ0ERE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：gcloud-pg
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that the log_min_duration_statement database flag is set to -1 (i.e., disabled) for all your Google Cloud PostgreSQL database instances. The log_min_duration_statement flag controls the minimum execution time of a statement for it to be logged. Setting it to any value other than -1 can result in excessive logging and potential performance issues.

## PoC

```yaml
id: gcloud-pg-log-min-duration-statement-enabled

info:
  name: Log Min Duration Statement Enabled in PostgreSQL Database Instances
  author: princechaddha
  severity: medium
  description: |
    Ensure that the log_min_duration_statement database flag is set to -1 (i.e., disabled) for all your Google Cloud PostgreSQL database instances. The log_min_duration_statement flag controls the minimum execution time of a statement for it to be logged. Setting it to any value other than -1 can result in excessive logging and potential performance issues.
  impact: |
    Enabling the log_min_duration_statement flag with a value other than -1 may cause excessive logging, leading to potential performance degradation and unnecessary storage usage.
  remediation: |
    Set the log_min_duration_statement flag to -1 in your PostgreSQL database instance configuration to disable logging based on statement duration.
  reference:
    - https://cloud.google.com/sql/docs/postgres/flags
  tags: cloud,devops,gcp,gcloud,google-cloud-sql,postgresql,gcp-cloud-config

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
      gcloud sql instances list --project $projectId --filter='DATABASE_VERSION:POSTGRES*' --format="json(name)"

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
      gcloud sql instances describe $sqlInstance --project $projectId --format=json | jq '.settings.databaseFlags // [] | .[] | select(.name=="log_min_duration_statement") | .value'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "-1"
        negative: true

      - type: regex
        regex:
          - '^(?:100|[1-9][0-9]?)$'

    extractors:
      - type: dsl
        dsl:
          - '"The log_min_duration_statement flag is set to a non-compliant value for PostgreSQL instance " + sqlInstance + " in project " + projectId'
# digest: 4a0a00473045022059a0fd7e8446a9906d99f57cc2c0864b2eba2152114b70173da208aef1f97b71022100ab925435b907e15b192767759af247098e01ac2ed5b01cf3c3a1f574b5a698c3:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-pg-log-min-duration-statement-enabled-log-min-duration-statement-enabled-in-postgre.yaml`](../../pocs/2025/2025_gcloud-pg-log-min-duration-statement-enabled-log-min-duration-statement-enabled-in-postgre.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/sql/gcloud-pg-log-min-duration-statement-enabled.yaml
- https://cloud-kb.sentinelone.com/migration/postgresql-min-duration-logs-enabled
- https://stackoverflow.com/questions/50138337/logging-slow-queries-on-google-cloud-sql-postgresql-instances
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/CloudSQL/disable-log-min-duration-statement-flag.html
- https://docs.cloud.google.com/sql/docs/postgres/flags
- https://docs.cloud.google.com/sql/docs/postgres/logging
- https://cloudanix.com/docs/gcp/audit/gcpsqlmonitoring/rules/sql_log_min_duration_statement_flag
- https://www.tenable.com/audits/items/CIS_Google_Cloud_Platform_v1.3.0_L1.audit:6a69832eeeffca4310d16beb0609f840
- https://groups.google.com/g/google-cloud-sql-discuss/c/0D5bfKrqJxA
- https://postgresqlco.nf/doc/en/param/log_min_duration_statement/
- https://hub.steampipe.io/plugins/turbot/gcp/queries/sql/sql_instance_postgresql_log_min_duration_statement_database_flag_disabled
