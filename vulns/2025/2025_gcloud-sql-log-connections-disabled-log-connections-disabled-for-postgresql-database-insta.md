---
title: 'gcloud-sql-log-connections-disabled: Log Connections Disabled for PostgreSQL Database Instances'
cve: ''
severity: 中危
type: ''
vendor: postgresql
product: gcloud sql log connections disabled
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/sql/gcloud-sql-log-connections-disabled.yaml
biupoc_url: https://poc.biu.life/ti/gIZHQfwtmAUdcowO3NEsI-Ys5HuTvitVd5jxtfOhLb8AGKVgzNIz0_NtdB_0nYuJFPk3bmykMxrFQwXv1T42x10v1oM5jvJ-ebkCURBDBtLM41uJta9Vbpq_raP8ZEQn_Ugv6Uon
references:
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/google-cloud-policies/cloud-sql-policies/bc-gcp-sql-3
- https://cloud-kb.sentinelone.com/postgresql-connection-logs-disabled
- https://www.binadox.com/blog/binadox-article-enable-log-connections-flag/
- https://www.binadox.com/blog/binadox-article-enable-log-disconnections-flag/
- https://support.icompaas.com/support/solutions/articles/62000233033-6-2-2-ensure-that-the-log-connections-database-flag-for-cloud-sql-postgresql-instance-is-set-to-on
- https://docs.cloud.google.com/sql/docs/postgres/troubleshooting
- https://www.tenable.com/audits/items/CIS_Google_Cloud_Platform_v3.0.0_L1.audit:d9311c959bea0cc3388055c6c79474da
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/sql/gcloud-postgresql-log-checkpoints-disabled.yaml
---

# gcloud-sql-log-connections-disabled: Log Connections Disabled for PostgreSQL Database Instances

> 数据来源：[BiuPoC](https://poc.biu.life/ti/gIZHQfwtmAUdcowO3NEsI-Ys5HuTvitVd5jxtfOhLb8AGKVgzNIz0_NtdB_0nYuJFPk3bmykMxrFQwXv1T42x10v1oM5jvJ-ebkCURBDBtLM41uJta9Vbpq_raP8ZEQn_Ugv6Uon) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：gcloud sql log connections disabled
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that the "log_connections" database flag is enabled for your Google Cloud PostgreSQL database instances. The "log_connections" flag causes each attempted connection to the database instance to be logged, including successful client authentication requests. This flag helps with monitoring and auditing database access. Only PostgreSQL database administrators can change this parameter at session start, and it cannot be changed after the session starts.

## PoC

```yaml
id: gcloud-sql-log-connections-disabled

info:
  name: Log Connections Disabled for PostgreSQL Database Instances
  author: princechaddha
  severity: medium
  description: |
    Ensure that the "log_connections" database flag is enabled for your Google Cloud PostgreSQL database instances. The "log_connections" flag causes each attempted connection to the database instance to be logged, including successful client authentication requests. This flag helps with monitoring and auditing database access. Only PostgreSQL database administrators can change this parameter at session start, and it cannot be changed after the session starts.
  impact: |
    If "log_connections" is not enabled, you may lose critical information about database connections, impacting monitoring and security auditing capabilities.
  remediation: |
    Enable the "log_connections" database flag for your PostgreSQL instances in Google Cloud. This can be done by updating the instance settings and applying the change.
  reference:
    - https://cloud.google.com/sql/docs/postgres/configure-database-flags
  tags: cloud,devops,gcp,gcloud,google-cloud-sql,gcp-cloud-config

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
      gcloud sql instances describe $sqlInstance --format="json(settings.databaseFlags)" | jq '.[] | select(.name=="log_connections") | .value'

    matchers:
      - type: word
        words:
          - 'off'

    extractors:
      - type: dsl
        dsl:
          - '"Log Connections flag is disabled for PostgreSQL instance " + sqlInstance + " in project: " + projectId'
# digest: 4b0a0048304602210098225a47fca34612b19b9cfe7699abd9bb62d6292510e790bd3bcf464f223a200221008c9489a0d0ee6feda8bc7517eec86ae3b94fafc42b815f6d6d558ce56ba3acce:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-sql-log-connections-disabled-log-connections-disabled-for-postgresql-database-insta.yaml`](../../pocs/2025/2025_gcloud-sql-log-connections-disabled-log-connections-disabled-for-postgresql-database-insta.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/sql/gcloud-sql-log-connections-disabled.yaml
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/google-cloud-policies/cloud-sql-policies/bc-gcp-sql-3
- https://cloud-kb.sentinelone.com/postgresql-connection-logs-disabled
- https://www.binadox.com/blog/binadox-article-enable-log-connections-flag/
- https://www.binadox.com/blog/binadox-article-enable-log-disconnections-flag/
- https://support.icompaas.com/support/solutions/articles/62000233033-6-2-2-ensure-that-the-log-connections-database-flag-for-cloud-sql-postgresql-instance-is-set-to-on
- https://docs.cloud.google.com/sql/docs/postgres/troubleshooting
- https://www.tenable.com/audits/items/CIS_Google_Cloud_Platform_v3.0.0_L1.audit:d9311c959bea0cc3388055c6c79474da
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/sql/gcloud-postgresql-log-checkpoints-disabled.yaml
