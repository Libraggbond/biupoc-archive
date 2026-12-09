---
title: 'gcloud-sql-log-lock-waits-disabled: Log Lock Waits Flag Disabled for PostgreSQL Database Instances'
cve: ''
severity: 中危
type: ''
vendor: postgresql
product: gcloud sql log
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/sql/gcloud-sql-log-lock-waits-disabled.yaml
biupoc_url: https://poc.biu.life/ti/kcjzUq3Bx9Lpzu-TtpMaB6rigcO6FGd64zFL94nfc7oL9fa0DQjKxqLHw-HyouyvqIJvQTGitr2PmhnoUqYuy6WqMMomXRwQJ7eyOeo-fVxdw9Z8Qs27VNbZX1OI6UasUtN0BtrgGBDdQ0Rx
references:
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/CloudSQL/enable-log-lock-waits-flag.html
- https://cloud-kb.sentinelone.com/migration/postgresql-lock-wait-logs-disabled
- https://www.binadox.com/blog/binadox-article-enable-log-lock-waits-flag/
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/google-cloud-policies/cloud-sql-policies/bc-gcp-sql-5
- https://docs.cloud.google.com/sql/docs/postgres/flags
- https://aquasecurity.github.io/tfsec/v1.28.11/checks/google/sql/pg-log-lock-waits/
- https://guides.spectralops.io/docs/d9_gcp_log_04
- https://pganalyze.com/blog/5mins-postgres-lock-monitoring-lwlock-log-lock-waits
- https://www.tenable.com/audits/items/CIS_Google_Cloud_Platform_v1.2.0_L1.audit:eaa4341d395773eeb8102060f4dd6d9a
- https://blog.notmyhostna.me/posts/lock-contention-on-google-cloud-sql-postgres
---

# gcloud-sql-log-lock-waits-disabled: Log Lock Waits Flag Disabled for PostgreSQL Database Instances

> 数据来源：[BiuPoC](https://poc.biu.life/ti/kcjzUq3Bx9Lpzu-TtpMaB6rigcO6FGd64zFL94nfc7oL9fa0DQjKxqLHw-HyouyvqIJvQTGitr2PmhnoUqYuy6WqMMomXRwQJ7eyOeo-fVxdw9Z8Qs27VNbZX1OI6UasUtN0BtrgGBDdQ0Rx) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：gcloud sql log
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that the "log_lock_waits" database flag is enabled for all your Google Cloud PostgreSQL database instances to improve database performance monitoring and troubleshooting.

## PoC

```yaml
id: gcloud-sql-log-lock-waits-disabled

info:
  name: Log Lock Waits Flag Disabled for PostgreSQL Database Instances
  author: princechaddha
  severity: medium
  description: |
    Ensure that the "log_lock_waits" database flag is enabled for all your Google Cloud PostgreSQL database instances to improve database performance monitoring and troubleshooting.
  impact: |
    Disabling the "log_lock_waits" flag can lead to reduced visibility into database lock wait events, which may result in difficulty identifying and resolving performance bottlenecks.
  remediation: |
    Enable the "log_lock_waits" database flag for all PostgreSQL database instances in your Google Cloud environment. This ensures better monitoring and identification of lock wait issues.
  reference:
    - https://cloud.google.com/sql/docs/postgres/flags
  tags: cloud,devops,gcp,gcloud,google-cloud-sql,postgreSQL,gcp-cloud-config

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
      gcloud sql instances describe $sqlInstance --format="json(settings.databaseFlags)" | jq '.[]? | select(.name=="log_lock_waits") | .value'

    matchers:
      - type: word
        words:
          - '"off"'

    extractors:
      - type: dsl
        dsl:
          - '"Log Lock Waits Flag is not enabled for PostgreSQL Database Instance: " + sqlInstance + " in project: " + projectId'
# digest: 490a00463044022059cc59835a8e5ce142444e5120a97b0fc5f430955b6c9de08b2a0c304d2df5bd02206984240ac92b0398f79dbd7c300f6f1266eae59431a51512061a65b7eae9e000:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-sql-log-lock-waits-disabled-log-lock-waits-flag-disabled-for-postgresql-database-in.yaml`](../../pocs/2025/2025_gcloud-sql-log-lock-waits-disabled-log-lock-waits-flag-disabled-for-postgresql-database-in.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/sql/gcloud-sql-log-lock-waits-disabled.yaml
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/CloudSQL/enable-log-lock-waits-flag.html
- https://cloud-kb.sentinelone.com/migration/postgresql-lock-wait-logs-disabled
- https://www.binadox.com/blog/binadox-article-enable-log-lock-waits-flag/
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/google-cloud-policies/cloud-sql-policies/bc-gcp-sql-5
- https://docs.cloud.google.com/sql/docs/postgres/flags
- https://aquasecurity.github.io/tfsec/v1.28.11/checks/google/sql/pg-log-lock-waits/
- https://guides.spectralops.io/docs/d9_gcp_log_04
- https://pganalyze.com/blog/5mins-postgres-lock-monitoring-lwlock-log-lock-waits
- https://www.tenable.com/audits/items/CIS_Google_Cloud_Platform_v1.2.0_L1.audit:eaa4341d395773eeb8102060f4dd6d9a
- https://blog.notmyhostna.me/posts/lock-contention-on-google-cloud-sql-postgres
