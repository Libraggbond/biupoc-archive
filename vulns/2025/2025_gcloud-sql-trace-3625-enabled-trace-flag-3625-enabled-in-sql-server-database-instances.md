---
title: 'gcloud-sql-trace-3625-enabled: Trace Flag 3625 Enabled in SQL Server Database Instances'
cve: ''
severity: 中危
type: ''
vendor: microsoft
product: gcloud sql
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/sql/gcloud-sql-trace-3625-enabled.yaml
biupoc_url: https://poc.biu.life/ti/5e50PWqnZWj8m5VuXTQp77xlAxQple5hiMKWKJMz5V8GbIzFSWGIJJXefU0h0-WlJ4ZN9LhS3OzKeLhyXyAPKOAvE5AEEUt4wUuqJWntnGYKyhxo31XSlevqNt07GvsV4cDJH_ak
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/sql/gcloud-sql-trace-3625-enabled.yaml
- https://hub.prowler.com/check/cloudsql_instance_sqlserver_trace_flag
- https://docs.datadoghq.com/security/default_rules/def-000-6vu/
- https://www.tenable.com/audits/items/CIS_Google_Cloud_Platform_v3.0.0_L1.audit:374446bf38203f4e3fa341fd3d997620
- https://support.icompaas.com/support/solutions/articles/62000233045-6-3-6-ensure-3625-trace-flag-database-flag-for-all-cloud-sql-server-instances-is-set-to-on-aut
- https://docs.cloud.google.com/sql/docs/sqlserver/flags
- http://www.patrickkeisler.com/2023/12/how-to-test-trace-flag-3625/
- https://www.binadox.com/blog/binadox-article-disable-3625-trace-flag/
- https://cloudanix.com/docs/gcp/audit/gcpsqlmonitoring/rules/sql_trace_flag
- https://learn.microsoft.com/en-us/sql/t-sql/database-console-commands/dbcc-traceon-trace-flags-transact-sql?view=sql-server-ver17
---

# gcloud-sql-trace-3625-enabled: Trace Flag 3625 Enabled in SQL Server Database Instances

> 数据来源：[BiuPoC](https://poc.biu.life/ti/5e50PWqnZWj8m5VuXTQp77xlAxQple5hiMKWKJMz5V8GbIzFSWGIJJXefU0h0-WlJ4ZN9LhS3OzKeLhyXyAPKOAvE5AEEUt4wUuqJWntnGYKyhxo31XSlevqNt07GvsV4cDJH_ak) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：gcloud sql
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that the 3625 trace flag is turned off for all your Google Cloud SQL Server database instances to follow security best practices. Trace flag 3625 controls the format of certain error messages, which may reveal sensitive information if enabled.

## PoC

```yaml
id: gcloud-sql-trace-3625-enabled

info:
  name: Trace Flag 3625 Enabled in SQL Server Database Instances
  author: princechaddha
  severity: medium
  description: |
    Ensure that the 3625 trace flag is turned off for all your Google Cloud SQL Server database instances to follow security best practices. Trace flag 3625 controls the format of certain error messages, which may reveal sensitive information if enabled.
  impact: |
    Enabling the 3625 trace flag may expose sensitive information through detailed error messages, potentially violating security best practices and compliance requirements.
  remediation: |
    Disable the 3625 trace flag in your SQL Server database instance configuration to enhance security and protect sensitive information.
  reference:
    - https://cloud.google.com/sql/docs/sqlserver/flags
  tags: cloud,devops,gcp,gcloud,google-cloud-sql,sqlserver,gcp-cloud-config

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
      gcloud sql instances list --project $projectId --filter='DATABASE_VERSION:SQLSERVER*' --format="json(name)"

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
      gcloud sql instances describe $sqlInstance --project $projectId --format=json | jq '.settings.databaseFlags // [] | map(select(.name=="3625")) | .[].value'

    matchers:
      - type: word
        words:
          - 'on'

    extractors:
      - type: dsl
        dsl:
          - '"The 3625 trace flag is enabled for SQL Server instance " + sqlInstance + " in project " + projectId'
# digest: 4a0a00473045022100fabf4bdd0819f315ded887e8fbfa2e43433ee540e0f7949cd3f5c6e6b53a8e1202203391c86be2aa663853a2015113b1eecacbaed38eaee1ecebba88e7d9c0729712:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-sql-trace-3625-enabled-trace-flag-3625-enabled-in-sql-server-database-instances.yaml`](../../pocs/2025/2025_gcloud-sql-trace-3625-enabled-trace-flag-3625-enabled-in-sql-server-database-instances.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/sql/gcloud-sql-trace-3625-enabled.yaml
- https://hub.prowler.com/check/cloudsql_instance_sqlserver_trace_flag
- https://docs.datadoghq.com/security/default_rules/def-000-6vu/
- https://www.tenable.com/audits/items/CIS_Google_Cloud_Platform_v3.0.0_L1.audit:374446bf38203f4e3fa341fd3d997620
- https://support.icompaas.com/support/solutions/articles/62000233045-6-3-6-ensure-3625-trace-flag-database-flag-for-all-cloud-sql-server-instances-is-set-to-on-aut
- https://docs.cloud.google.com/sql/docs/sqlserver/flags
- http://www.patrickkeisler.com/2023/12/how-to-test-trace-flag-3625/
- https://www.binadox.com/blog/binadox-article-disable-3625-trace-flag/
- https://cloudanix.com/docs/gcp/audit/gcpsqlmonitoring/rules/sql_trace_flag
- https://learn.microsoft.com/en-us/sql/t-sql/database-console-commands/dbcc-traceon-trace-flags-transact-sql?view=sql-server-ver17
