---
title: 'gcloud-pg-log-min-messages-flag-not-configured: Log Min Messages Flag Not Configured Properly for PostgreSQL Instances'
cve: ''
severity: 中危
type: ''
vendor: postgresql
product: PostgreSQL
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/sql/gcloud-pg-log-min-messages-flag-not-configured.yaml
biupoc_url: https://poc.biu.life/ti/1C0YlpTnihm1Ca6SoUUPRKQ6lCNNRCt4qpceY9j_j0gYUePSpIErpDPLZqgi3A_XfQQOpgWKg4bb7Igf10Ze12CpK7rgDVB_dCCxjXTGrAcK-f9YdyOnkS6ggkRv7k0hOY3ssU6qxHOMh4k3uaX0i7mPv7cdqhtw
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/sql/gcloud-pg-log-min-messages-flag-not-configured.yaml
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/google-cloud-policies/cloud-sql-policies/bc-gcp-sql-6
- https://www.binadox.com/blog/binadox-article-log-min-messages-flag-postgresql/
- https://guides.spectralops.io/docs/d9_gcp_log_16
- https://www.tenable.com/audits/items/CIS_Google_Cloud_Platform_v1.2.0_L1.audit:eb8aebd9e35ddeb73d81f729f04833d5
- https://docs.datadoghq.com/security/default_rules/def-000-aat/
- https://docs.cloud.google.com/sql/docs/postgres/flags
- https://hub.prowler.com/check/cloudsql_instance_postgres_log_min_error_statement_flag
---

# gcloud-pg-log-min-messages-flag-not-configured: Log Min Messages Flag Not Configured Properly for PostgreSQL Instances

> 数据来源：[BiuPoC](https://poc.biu.life/ti/1C0YlpTnihm1Ca6SoUUPRKQ6lCNNRCt4qpceY9j_j0gYUePSpIErpDPLZqgi3A_XfQQOpgWKg4bb7Igf10Ze12CpK7rgDVB_dCCxjXTGrAcK-f9YdyOnkS6ggkRv7k0hOY3ssU6qxHOMh4k3uaX0i7mPv7cdqhtw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：PostgreSQL
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that the "log_min_messages" database flag configured for your Google Cloud PostgreSQL database instances has the appropriate severity level in accordance with your organization's logging policy. The "log_min_messages" flag defines the minimum severity level for messages to be logged. Valid levels include DEBUG5, DEBUG4, DEBUG3, DEBUG2, DEBUG1, INFO, NOTICE, WARNING, ERROR, LOG, FATAL, and PANIC.

## PoC

```yaml
id: gcloud-pg-log-min-messages-flag-not-configured

info:
  name: Log Min Messages Flag Not Configured Properly for PostgreSQL Instances
  author: princechaddha
  severity: medium
  description: |
    Ensure that the "log_min_messages" database flag configured for your Google Cloud PostgreSQL database instances has the appropriate severity level in accordance with your organization's logging policy. The "log_min_messages" flag defines the minimum severity level for messages to be logged. Valid levels include DEBUG5, DEBUG4, DEBUG3, DEBUG2, DEBUG1, INFO, NOTICE, WARNING, ERROR, LOG, FATAL, and PANIC.
  impact: |
    An improperly configured "log_min_messages" flag can result in insufficient logging, making it difficult to troubleshoot or audit issues, or excessive logging, which can impact performance and increase storage costs.
  remediation: |
    Set the "log_min_messages" flag to the appropriate severity level (e.g., ERROR) as per your organization's logging policy to balance logging effectiveness and performance.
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
      gcloud sql instances describe $sqlInstance --project $projectId --format=json | jq -r '.settings.databaseFlags[]? | select(.name=="log_min_messages") | .value // "null"'

    matchers:
      - type: word
        words:
          - 'null'

    extractors:
      - type: dsl
        dsl:
          - '"The log_min_messages flag is not configured properly or is set to an inappropriate value for PostgreSQL instance " + sqlInstance + " in project " + projectId'
# digest: 4b0a00483046022100afc14181844ae2c200dc8963212e9809eed2f3e3589b35a51305c363bf04f3c0022100de0b60a87999daf08e11fd0b5f15403a151192569bbe4602cda63a54ab2d97d4:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-pg-log-min-messages-flag-not-configured-log-min-messages-flag-not-configured-proper.yaml`](../../pocs/2025/2025_gcloud-pg-log-min-messages-flag-not-configured-log-min-messages-flag-not-configured-proper.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/sql/gcloud-pg-log-min-messages-flag-not-configured.yaml
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/google-cloud-policies/cloud-sql-policies/bc-gcp-sql-6
- https://www.binadox.com/blog/binadox-article-log-min-messages-flag-postgresql/
- https://guides.spectralops.io/docs/d9_gcp_log_16
- https://www.tenable.com/audits/items/CIS_Google_Cloud_Platform_v1.2.0_L1.audit:eb8aebd9e35ddeb73d81f729f04833d5
- https://docs.datadoghq.com/security/default_rules/def-000-aat/
- https://docs.cloud.google.com/sql/docs/postgres/flags
- https://hub.prowler.com/check/cloudsql_instance_postgres_log_min_error_statement_flag
