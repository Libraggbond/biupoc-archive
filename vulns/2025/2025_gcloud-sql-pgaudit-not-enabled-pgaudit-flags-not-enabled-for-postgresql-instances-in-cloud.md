---
title: 'gcloud-sql-pgaudit-not-enabled: pgAudit Flags Not Enabled for PostgreSQL Instances in Cloud SQL'
cve: ''
severity: 中危
type: ''
vendor: postgresql
product: Google Cloud SQL
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/sql/gcloud-sql-pgaudit-not-enabled.yaml
biupoc_url: https://poc.biu.life/ti/P8JV0lOFpK2nemyrgGGAkOsTjrFmJgkwIxjG8VAS0qjIWR5ct5402R4xvvGfN0kywUU6MxRHNJ8-9XjNan_CqwjG6txwSmcCI9nOglW9hFwmb7Hagg0cAG-9dNCxYkm28VM2CjjFMBffqx7g
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/sql/gcloud-sql-pgaudit-not-enabled.yaml
- https://cloud.google.com/sql/docs/postgres/pg-audit
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/CloudSQL/postgre-sql-audit-flag.html
- https://www.tenable.com/audits/items/CIS_Google_Cloud_Platform_v2.0.0_L1.audit:410c4a4cb1098601b8ea55f9cc46d475
- https://stackoverflow.com/questions/69633522/pgaudit-not-logging-anything-in-gcp-cloud-sql
- https://guides.spectralops.io/docs/d9_gcp_log_29
- https://discuss.google.dev/t/after-enabling-pgaudit-queries-are-not-being-properly-logged-in-the-logging-system/144328
- https://medium.com/google-cloud/audit-logs-on-steroids-with-cloud-sql-for-postgresql-and-pgaudit-d1fdf8725faf
- https://cloudanix.com/docs/gcp/audit/gcpsqlmonitoring/rules/sql_enable_pgaudit_flag
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/google-cloud-policies/logging-policies-1/bc-google-cloud-110
---

# gcloud-sql-pgaudit-not-enabled: pgAudit Flags Not Enabled for PostgreSQL Instances in Cloud SQL

> 数据来源：[BiuPoC](https://poc.biu.life/ti/P8JV0lOFpK2nemyrgGGAkOsTjrFmJgkwIxjG8VAS0qjIWR5ct5402R4xvvGfN0kywUU6MxRHNJ8-9XjNan_CqwjG6txwSmcCI9nOglW9hFwmb7Hagg0cAG-9dNCxYkm28VM2CjjFMBffqx7g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Google Cloud SQL
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that the "cloudsql.enable_pgaudit" and "pgaudit.log" database flags are enabled for your Google Cloud PostgreSQL server instances to enable database auditing. These configurations are crucial for compliance with government, financial, and ISO certifications.

## PoC

```yaml
id: gcloud-sql-pgaudit-not-enabled

info:
  name: pgAudit Flags Not Enabled for PostgreSQL Instances in Cloud SQL
  author: princechaddha
  severity: medium
  description: |
    Ensure that the "cloudsql.enable_pgaudit" and "pgaudit.log" database flags are enabled for your Google Cloud PostgreSQL server instances to enable database auditing. These configurations are crucial for compliance with government, financial, and ISO certifications.
  impact: |
    Without pgAudit and log configurations, critical database activities may go unmonitored, potentially leading to non-compliance with regulatory standards and increasing the risk of security incidents.
  remediation: |
    Configure your PostgreSQL instances with the "cloudsql.enable_pgaudit" flag set to "on" and the "pgaudit.log" flag set to "all". These settings enable enhanced auditing capabilities.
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
      gcloud sql instances describe $sqlInstance --format=json | jq '.settings.databaseFlags[]? | select(.name=="cloudsql.enable_pgaudit") | .value'

    matchers:
      - type: word
        words:
          - 'off'

    extractors:
      - type: dsl
        dsl:
          - '"Cloud SQL instance " + sqlInstance + " in project " + projectId + " has pgAudit flag disabled (cloudsql.enable_pgaudit=off or pgaudit.log!=all)."'
# digest: 4a0a004730450220471a57ddf94cdf8436fb9aa6bb169b4c074528262486b7dfb93434ae87e0230b022100b0f1685f7b43682b3c991f8282774f91f8639322db02fde9b3c8f72dd267a7a5:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-sql-pgaudit-not-enabled-pgaudit-flags-not-enabled-for-postgresql-instances-in-cloud.yaml`](../../pocs/2025/2025_gcloud-sql-pgaudit-not-enabled-pgaudit-flags-not-enabled-for-postgresql-instances-in-cloud.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/sql/gcloud-sql-pgaudit-not-enabled.yaml
- https://cloud.google.com/sql/docs/postgres/pg-audit
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/CloudSQL/postgre-sql-audit-flag.html
- https://www.tenable.com/audits/items/CIS_Google_Cloud_Platform_v2.0.0_L1.audit:410c4a4cb1098601b8ea55f9cc46d475
- https://stackoverflow.com/questions/69633522/pgaudit-not-logging-anything-in-gcp-cloud-sql
- https://guides.spectralops.io/docs/d9_gcp_log_29
- https://discuss.google.dev/t/after-enabling-pgaudit-queries-are-not-being-properly-logged-in-the-logging-system/144328
- https://medium.com/google-cloud/audit-logs-on-steroids-with-cloud-sql-for-postgresql-and-pgaudit-d1fdf8725faf
- https://cloudanix.com/docs/gcp/audit/gcpsqlmonitoring/rules/sql_enable_pgaudit_flag
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/google-cloud-policies/logging-policies-1/bc-google-cloud-110
