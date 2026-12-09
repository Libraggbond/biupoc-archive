---
title: 'gcloud-sql-cross-db-ownership-chaining-enabled: Cross DB Ownership Chaining Enabled in SQL Server Database Instances'
cve: ''
severity: 中危
type: ''
vendor: microsoft
product: gcloud sql
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/sql/gcloud-sql-cross-db-ownership-chaining-enabled.yaml
biupoc_url: https://poc.biu.life/ti/tfG80ZdnG7_JRG6xFmNY55WI7Hcacy9Tps8waLuGXy2gw9G0bZtxLc6t4ZjH0vNqry3U6W4UKef1r8dXdgYCrTYVldR7ZLhZsjH66nov9xcrN1l1H7-1YE1Pvt8JUTAAtCQujZc4z_TheVEriu5g__Cw2HZGeQ
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/sql/gcloud-sql-cross-db-ownership-chaining-enabled.yaml
- https://cloud-kb.sentinelone.com/sql-cross-db-ownership-chaining-enabled
- https://www.tenable.com/audits/items/CIS_Google_Cloud_Platform_v1.2.0_L1.audit:2463567e16ad705122e3ad79d096a4b1
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/google-cloud-policies/cloud-sql-policies/bc-gcp-sql-9
- https://docs.datadoghq.com/security/default_rules/def-000-uuk/
- https://dba.stackexchange.com/questions/220907/why-is-cross-db-ownership-chaining-on-by-default-for-system-db
- https://kloudle.com/academy/how-to-disable-the-database-flag-cross-db-ownership-chaining-for-cloud-sql-on-the-sql-server-instance-in-google-cloud-via-cli/
- https://learn.microsoft.com/en-us/sql/database-engine/configure-windows/cross-db-ownership-chaining-server-configuration-option?view=sql-server-ver17
- https://docs.cloud.google.com/sql/docs/sqlserver/flags
- https://aquasecurity.github.io/tfsec/v1.0.0-rc.3/checks/google/sql/no-cross-db-ownership-chaining/
- https://support.icompaas.com/support/solutions/articles/62000233041-6-3-2-ensure-the-cross-db-ownership-chaining-database-flag-for-cloud-sql-sql-server-instance-is-set
---

# gcloud-sql-cross-db-ownership-chaining-enabled: Cross DB Ownership Chaining Enabled in SQL Server Database Instances

> 数据来源：[BiuPoC](https://poc.biu.life/ti/tfG80ZdnG7_JRG6xFmNY55WI7Hcacy9Tps8waLuGXy2gw9G0bZtxLc6t4ZjH0vNqry3U6W4UKef1r8dXdgYCrTYVldR7ZLhZsjH66nov9xcrN1l1H7-1YE1Pvt8JUTAAtCQujZc4z_TheVEriu5g__Cw2HZGeQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：gcloud sql
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that the "cross db ownership chaining" database flag is disabled for your Google Cloud SQL Server database instances. This flag, when enabled, can potentially introduce security risks by allowing cross-database access without explicit permissions.

## PoC

```yaml
id: gcloud-sql-cross-db-ownership-chaining-enabled

info:
  name: Cross DB Ownership Chaining Enabled in SQL Server Database Instances
  author: princechaddha
  severity: medium
  description: |
    Ensure that the "cross db ownership chaining" database flag is disabled for your Google Cloud SQL Server database instances. This flag, when enabled, can potentially introduce security risks by allowing cross-database access without explicit permissions.
  impact: |
    Enabling the "cross db ownership chaining" flag can lead to potential security vulnerabilities by allowing unauthorized access across databases.
  remediation: |
    Disable the "cross db ownership chaining" flag in your SQL Server database instance configuration to prevent unauthorized cross-database access.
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
      gcloud sql instances list --project $projectId --filter=DATABASE_VERSION:SQLSERVER* --format="json(name)"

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
      gcloud sql instances describe $sqlInstance --project $projectId --format=json | jq -r '.settings.databaseFlags[]? | select(.name=="cross db ownership chaining") | .value // "null"'

    matchers:
      - type: word
        words:
          - 'on'

    extractors:
      - type: dsl
        dsl:
          - '"The cross db ownership chaining flag is enabled for SQL Server instance " + sqlInstance + " in project " + projectId'
# digest: 490a00463044022016461f9616320de94701ddd7c7f394e0a40de0e877e1f3da6ef060cf41ddeb9b02206e1d50c4a65743dc1af124f7d3c97a403007cb0ab5dd8c8478ee8f6ab4b782a7:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-sql-cross-db-ownership-chaining-enabled-cross-db-ownership-chaining-enabled-in-sql.yaml`](../../pocs/2025/2025_gcloud-sql-cross-db-ownership-chaining-enabled-cross-db-ownership-chaining-enabled-in-sql.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/sql/gcloud-sql-cross-db-ownership-chaining-enabled.yaml
- https://cloud-kb.sentinelone.com/sql-cross-db-ownership-chaining-enabled
- https://www.tenable.com/audits/items/CIS_Google_Cloud_Platform_v1.2.0_L1.audit:2463567e16ad705122e3ad79d096a4b1
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/google-cloud-policies/cloud-sql-policies/bc-gcp-sql-9
- https://docs.datadoghq.com/security/default_rules/def-000-uuk/
- https://dba.stackexchange.com/questions/220907/why-is-cross-db-ownership-chaining-on-by-default-for-system-db
- https://kloudle.com/academy/how-to-disable-the-database-flag-cross-db-ownership-chaining-for-cloud-sql-on-the-sql-server-instance-in-google-cloud-via-cli/
- https://learn.microsoft.com/en-us/sql/database-engine/configure-windows/cross-db-ownership-chaining-server-configuration-option?view=sql-server-ver17
- https://docs.cloud.google.com/sql/docs/sqlserver/flags
- https://aquasecurity.github.io/tfsec/v1.0.0-rc.3/checks/google/sql/no-cross-db-ownership-chaining/
- https://support.icompaas.com/support/solutions/articles/62000233041-6-3-2-ensure-the-cross-db-ownership-chaining-database-flag-for-cloud-sql-sql-server-instance-is-set
