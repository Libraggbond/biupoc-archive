---
title: 'gcloud-pg-log-planner-stats-enabled: Log Planner Stats Enabled in PostgreSQL Database Instances'
cve: ''
severity: 中危
type: ''
vendor: postgresql
product: gcloud pg log planner stats enabled
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/sql/gcloud-pg-log-planner-stats-enabled.yaml
biupoc_url: https://poc.biu.life/ti/xkUGlhbPAsjBeAycJJjUfsbjf6S1q6T4j94AQW9jyDHQyYWFdeI4NFPL0gKWNkS21fmZp6QaSV8xRXmGdV5Ft_NgnUj_3jOf0xbU_R8CHpi27VVEjAApFQF_XtXTfKQ_TO2cJbje-g
references:
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/CloudSQL/disable-log-planner-stats-flag.html
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/google-cloud-policies/logging-policies-1/bc-gcp-2-16
- https://www.binadox.com/blog/binadox-article-disable-log-planner-stats-flag/
- https://www.tenable.com/audits/items/CIS_Google_Cloud_Platform_v1.2.0_L2.audit:9cbdf6d206cb7d44cfb2f6f830f0a020
- https://cloud.google.com/sql/docs/postgres/flags
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/sql/gcloud-pg-log-executor-stats-enabled.yaml
- https://docs.cloud.google.com/sql/docs/postgres/logging
- https://cloud.google.com/blog/products/databases/guide-to-the-database-observability-with-cloud-sql
---

# gcloud-pg-log-planner-stats-enabled: Log Planner Stats Enabled in PostgreSQL Database Instances

> 数据来源：[BiuPoC](https://poc.biu.life/ti/xkUGlhbPAsjBeAycJJjUfsbjf6S1q6T4j94AQW9jyDHQyYWFdeI4NFPL0gKWNkS21fmZp6QaSV8xRXmGdV5Ft_NgnUj_3jOf0xbU_R8CHpi27VVEjAApFQF_XtXTfKQ_TO2cJbje-g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：gcloud pg log planner stats enabled
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that the log_planner_stats database flag is disabled for your Google Cloud PostgreSQL database instances in order to avoid performance issues caused by excessive logging. The log_planner_stats flag controls the inclusion of PostgreSQL planner performance statistics in the PostgreSQL logs for each query.

## PoC

```yaml
id: gcloud-pg-log-planner-stats-enabled

info:
  name: Log Planner Stats Enabled in PostgreSQL Database Instances
  author: princechaddha
  severity: medium
  description: |
    Ensure that the log_planner_stats database flag is disabled for your Google Cloud PostgreSQL database instances in order to avoid performance issues caused by excessive logging. The log_planner_stats flag controls the inclusion of PostgreSQL planner performance statistics in the PostgreSQL logs for each query.
  impact: |
    Enabling the log_planner_stats flag may lead to significant performance degradation due to excessive logging, impacting the database's overall efficiency.
  remediation: |
    Disable the log_planner_stats flag in your PostgreSQL database instance configuration to prevent performance issues caused by excessive logging.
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
      gcloud sql instances describe $sqlInstance --project $projectId --format=json | jq '.settings.databaseFlags // [] | .[] | select(.name=="log_planner_stats") | .value'

    matchers:
      - type: word
        words:
          - 'on'

    extractors:
      - type: dsl
        dsl:
          - '"The log_planner_stats flag is enabled for PostgreSQL instance " + sqlInstance + " in project " + projectId'
# digest: 490a004630440220781d7f2de970ecb796d59a50d7c39cc04de36071d57aada59996d4ab24c8aca602206bf965fc0978cab7609b57e03d83d4c5995ebf492e221f4473a5a2fe7cd01afc:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-pg-log-planner-stats-enabled-log-planner-stats-enabled-in-postgresql-database-insta.yaml`](../../pocs/2025/2025_gcloud-pg-log-planner-stats-enabled-log-planner-stats-enabled-in-postgresql-database-insta.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/sql/gcloud-pg-log-planner-stats-enabled.yaml
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/CloudSQL/disable-log-planner-stats-flag.html
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/google-cloud-policies/logging-policies-1/bc-gcp-2-16
- https://www.binadox.com/blog/binadox-article-disable-log-planner-stats-flag/
- https://www.tenable.com/audits/items/CIS_Google_Cloud_Platform_v1.2.0_L2.audit:9cbdf6d206cb7d44cfb2f6f830f0a020
- https://cloud.google.com/sql/docs/postgres/flags
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/sql/gcloud-pg-log-executor-stats-enabled.yaml
- https://docs.cloud.google.com/sql/docs/postgres/logging
- https://cloud.google.com/blog/products/databases/guide-to-the-database-observability-with-cloud-sql
