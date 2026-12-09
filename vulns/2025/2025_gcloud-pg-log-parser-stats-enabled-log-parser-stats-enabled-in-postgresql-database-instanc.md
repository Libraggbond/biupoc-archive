---
title: 'gcloud-pg-log-parser-stats-enabled: Log Parser Stats Enabled in PostgreSQL Database Instances'
cve: ''
severity: 中危
type: ''
vendor: postgresql
product: gcloud pg log parser stats enabled
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/sql/gcloud-pg-log-parser-stats-enabled.yaml
biupoc_url: https://poc.biu.life/ti/pcXSLfap5QJj_Org-bXDBracbgg160ZXklZCoVyUDQpls09hfLFkiP0SW1ZOBlF0q_rYLsYYKSh9WwUXaFJSIiNE5qtClD-vzeTqr21naQdUNSDsRbw2ilA6m59xFn9R1MrWrp6qDQ
references:
- https://orca.security/resources/blog/postgresql-instance-with-log-statement-stats-enabled/
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/google-cloud-policies/logging-policies-1/bc-gcp-2-15
- https://www.tenable.com/audits/items/CIS_Google_Cloud_Platform_v1.2.0_L2.audit:209e3e754c6fb4839a6938783134580b
- https://postgresqlco.nf/doc/en/param/log_parser_stats/
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/CloudSQL/disable-log-statement-stats-flag.html
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/sql/gcloud-pg-log-executor-stats-enabled.yaml
- https://www.binadox.com/blog/binadox-article-disable-log-parser-stats-flag/
- https://gsl.dome9.com/D9.GCP.AAA.08.html
- https://docs.cloud.google.com/sql/docs/postgres/flags
- https://docs.cloud.google.com/security-command-center/docs/how-to-remediate-security-health-analytics-findings
---

# gcloud-pg-log-parser-stats-enabled: Log Parser Stats Enabled in PostgreSQL Database Instances

> 数据来源：[BiuPoC](https://poc.biu.life/ti/pcXSLfap5QJj_Org-bXDBracbgg160ZXklZCoVyUDQpls09hfLFkiP0SW1ZOBlF0q_rYLsYYKSh9WwUXaFJSIiNE5qtClD-vzeTqr21naQdUNSDsRbw2ilA6m59xFn9R1MrWrp6qDQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：gcloud pg log parser stats enabled
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that the "log_parser_stats" database flag is turned off for your Google Cloud PostgreSQL database instances in order to avoid performance issues caused by excessive logging. The PostgreSQL planner (PostgreSQL optimizer) is responsible for parsing and verifying the syntax of each query received by the database server. If the syntax is correct, a parse tree is built up; otherwise, an error is generated. The "log_parser_stats" flag controls the inclusion of parser performance statistics within PostgreSQL logs for each query made to the database.

## PoC

```yaml
id: gcloud-pg-log-parser-stats-enabled

info:
  name: Log Parser Stats Enabled in PostgreSQL Database Instances
  author: princechaddha
  severity: medium
  description: |
    Ensure that the "log_parser_stats" database flag is turned off for your Google Cloud PostgreSQL database instances in order to avoid performance issues caused by excessive logging. The PostgreSQL planner (PostgreSQL optimizer) is responsible for parsing and verifying the syntax of each query received by the database server. If the syntax is correct, a parse tree is built up; otherwise, an error is generated. The "log_parser_stats" flag controls the inclusion of parser performance statistics within PostgreSQL logs for each query made to the database.
  impact: |
    Enabling the "log_parser_stats" flag may lead to significant performance degradation due to excessive logging, impacting the database's overall efficiency.
  remediation: |
    Disable the "log_parser_stats" flag in your PostgreSQL database instance configuration to prevent performance issues caused by excessive logging.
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
      gcloud sql instances describe $sqlInstance --project $projectId --format=json | jq '.settings.databaseFlags // [] | map(select(.name=="log_parser_stats")) | .[].value'

    matchers:
      - type: word
        words:
          - 'on'

    extractors:
      - type: dsl
        dsl:
          - '"The log_parser_stats flag is enabled for PostgreSQL instance " + sqlInstance + " in project " + projectId'
# digest: 490a0046304402207cd67148da70cd462c83462044bbbf6bee6dd9a4cbd5a647b80238966681fe6602205ba972740f335e246e2cfe92dc38c2d872e4c0433bc25aa3546d811005bb2c22:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-pg-log-parser-stats-enabled-log-parser-stats-enabled-in-postgresql-database-instanc.yaml`](../../pocs/2025/2025_gcloud-pg-log-parser-stats-enabled-log-parser-stats-enabled-in-postgresql-database-instanc.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/sql/gcloud-pg-log-parser-stats-enabled.yaml
- https://orca.security/resources/blog/postgresql-instance-with-log-statement-stats-enabled/
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/google-cloud-policies/logging-policies-1/bc-gcp-2-15
- https://www.tenable.com/audits/items/CIS_Google_Cloud_Platform_v1.2.0_L2.audit:209e3e754c6fb4839a6938783134580b
- https://postgresqlco.nf/doc/en/param/log_parser_stats/
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/CloudSQL/disable-log-statement-stats-flag.html
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/sql/gcloud-pg-log-executor-stats-enabled.yaml
- https://www.binadox.com/blog/binadox-article-disable-log-parser-stats-flag/
- https://gsl.dome9.com/D9.GCP.AAA.08.html
- https://docs.cloud.google.com/sql/docs/postgres/flags
- https://docs.cloud.google.com/security-command-center/docs/how-to-remediate-security-health-analytics-findings
