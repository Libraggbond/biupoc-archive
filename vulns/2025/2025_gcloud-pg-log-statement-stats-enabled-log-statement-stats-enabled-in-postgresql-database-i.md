---
title: 'gcloud-pg-log-statement-stats-enabled: Log Statement Stats Enabled in PostgreSQL Database Instances'
cve: ''
severity: 中危
type: ''
vendor: postgresql
product: gcloud-pg
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/sql/gcloud-pg-log-statement-stats-enabled.yaml
biupoc_url: https://poc.biu.life/ti/oj2kS95mm8NZFQiu6lWrQhlAV6Jm0SpABPO9t4-7gw5seCL_H5Ong-llzSslUMLlPvawmcjsFxW1eHvxBHFRE6-XS-BvgZvtKbyWoMqvdAAL5FaJlb7CwLcRqmkcS0E1Ji-v2zEOEko
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/sql/gcloud-pg-log-statement-stats-enabled.yaml
- https://orca.security/resources/blog/postgresql-instance-with-log-statement-stats-enabled/
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/CloudSQL/disable-log-statement-stats-flag.html
- https://stackoverflow.com/questions/72317514/how-to-enable-google-cloud-postgresql-log-statements-to-one-database-role-only
- https://docs.cloud.google.com/sql/docs/postgres/logging
- https://docs.cloud.google.com/security-command-center/docs/how-to-remediate-security-health-analytics-findings
- https://cve.imfht.com/poc_detail/7cde287359785dcd18708114fca204f1fae25b5b
---

# gcloud-pg-log-statement-stats-enabled: Log Statement Stats Enabled in PostgreSQL Database Instances

> 数据来源：[BiuPoC](https://poc.biu.life/ti/oj2kS95mm8NZFQiu6lWrQhlAV6Jm0SpABPO9t4-7gw5seCL_H5Ong-llzSslUMLlPvawmcjsFxW1eHvxBHFRE6-XS-BvgZvtKbyWoMqvdAAL5FaJlb7CwLcRqmkcS0E1Ji-v2zEOEko) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：gcloud-pg
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that the "log_statement_stats" database flag is disabled for your Google Cloud PostgreSQL database instances in order to avoid performance issues caused by excessive logging. The "log_statement_stats" configuration flag controls the inclusion of end-to-end performance statistics within PostgreSQL logs for each SQL query.

## PoC

```yaml
id: gcloud-pg-log-statement-stats-enabled

info:
  name: Log Statement Stats Enabled in PostgreSQL Database Instances
  author: princechaddha
  severity: medium
  description: |
    Ensure that the "log_statement_stats" database flag is disabled for your Google Cloud PostgreSQL database instances in order to avoid performance issues caused by excessive logging. The "log_statement_stats" configuration flag controls the inclusion of end-to-end performance statistics within PostgreSQL logs for each SQL query.
  impact: |
    Enabling the "log_statement_stats" flag may lead to significant performance degradation due to excessive logging, impacting the database's overall efficiency.
  remediation: |
    Disable the "log_statement_stats" flag in your PostgreSQL database instance configuration to prevent performance issues caused by excessive logging.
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
      gcloud sql instances describe $sqlInstance --project $projectId --format=json | jq '.settings.databaseFlags // [] | map(select(.name=="log_statement_stats")) | .[].value'

    matchers:
      - type: word
        words:
          - 'on'

    extractors:
      - type: dsl
        dsl:
          - '"The log_statement_stats flag is enabled for PostgreSQL instance " + sqlInstance + " in project " + projectId'
# digest: 4a0a00473045022055c2c14e86a7777aaba1fb27d2459d0f92041436277842bff389fc8fc390305402210099d9fb11c2e2c5b5c970f71ec0f1948fdf448fa6374c0c4799db539b29676b67:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-pg-log-statement-stats-enabled-log-statement-stats-enabled-in-postgresql-database-i.yaml`](../../pocs/2025/2025_gcloud-pg-log-statement-stats-enabled-log-statement-stats-enabled-in-postgresql-database-i.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/sql/gcloud-pg-log-statement-stats-enabled.yaml
- https://orca.security/resources/blog/postgresql-instance-with-log-statement-stats-enabled/
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/CloudSQL/disable-log-statement-stats-flag.html
- https://stackoverflow.com/questions/72317514/how-to-enable-google-cloud-postgresql-log-statements-to-one-database-role-only
- https://docs.cloud.google.com/sql/docs/postgres/logging
- https://docs.cloud.google.com/security-command-center/docs/how-to-remediate-security-health-analytics-findings
- https://cve.imfht.com/poc_detail/7cde287359785dcd18708114fca204f1fae25b5b
