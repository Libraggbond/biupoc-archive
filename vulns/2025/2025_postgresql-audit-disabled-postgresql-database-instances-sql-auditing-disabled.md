---
title: 'postgresql-audit-disabled: PostgreSQL Database Instances - SQL Auditing Disabled'
cve: ''
severity: 高危
type: ''
vendor: postgresql
product: PostgreSQL
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/alibaba/rds/postgresql-audit-disabled.yaml
biupoc_url: https://poc.biu.life/ti/IKRCwBjs_Rr_AYsHEcTHBXlebts2WXcxDCP_g4S0bNS1gIAjkJ2dadulmp229r26iVjacVN0AHQ1QSBJYCLMwKIpF7sfLhHhmMXlBrP9COaXZeU3XGqoonYx
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.1
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/google-cloud-policies/logging-policies-1/bc-google-cloud-110
- https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/Appendix.PostgreSQL.CommonDBATasks.pgaudit.auditing.html
- https://learn.microsoft.com/en-us/azure/postgresql/security/security-audit
- https://medium.com/google-cloud/audit-logs-on-steroids-with-cloud-sql-for-postgresql-and-pgaudit-d1fdf8725faf
- https://neon.com/blog/postgres-logging-vs-pgaudit
- https://supabase.com/docs/guides/database/extensions/pgaudit
- https://www.pythian.com/blog/12-essential-steps-for-a-comprehensive-postgresql-audit
- https://support.icompaas.com/support/solutions/articles/62000233039-6-2-8-ensure-the-cloudsql-enable-pgaudit-database-flag-for-each-cloud-sql-postgresql-instance-is-se
- https://www.tenable.com/audits/items/CIS_Google_Cloud_Platform_v2.0.0_L1.audit:410c4a4cb1098601b8ea55f9cc46d475
---

# postgresql-audit-disabled: PostgreSQL Database Instances - SQL Auditing Disabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/IKRCwBjs_Rr_AYsHEcTHBXlebts2WXcxDCP_g4S0bNS1gIAjkJ2dadulmp229r26iVjacVN0AHQ1QSBJYCLMwKIpF7sfLhHhmMXlBrP9COaXZeU3XGqoonYx) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：PostgreSQL
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

SQL auditing is disabled on the PostgreSQL database instances, meaning activities such as user queries and connection events are not logged. This may hinder the ability to track database activity, detect suspicious behavior, and comply with security auditing requirements.

## PoC

```yaml
id: postgresql-audit-disabled

info:
  name: PostgreSQL Database Instances - SQL Auditing Disabled
  author: DhiyaneshDK
  severity: high
  description: |
    SQL auditing is disabled on the PostgreSQL database instances, meaning activities such as user queries and connection events are not logged. This may hinder the ability to track database activity, detect suspicious behavior, and comply with security auditing requirements.
  reference:
    - https://www.trendmicro.com/cloudoneconformity/knowledge-base/alibaba-cloud/AlibabaCloud-RDS/enable-postgres-audit-logs.html
    - https://www.alibabacloud.com/help/en/rds/apsaradb-rds-for-postgresql/use-the-sql-explorer-and-audit-feature-on-an-apsaradb-rds-for-postgresql-instance
  metadata:
    max-request: 2
    verified: true
  tags: cloud,devops,aliyun,alibaba,alibaba-cloud-config,alibaba-rds

variables:
  region: "cn-hangzhou"

flow: |
  code(1)
  for(let DBInstanceId of iterate(template.dbinstanceid)){
    set("instance", DBInstanceId)
    code(2)
  }

self-contained: true

code:
  - engine:
      - sh
      - bash
    source: |
      aliyun rds DescribeDBInstances --Engine PostgreSQL --region $region

    extractors:
      - type: json
        name: dbinstanceid
        internal: true
        json:
          - '.Items.DBInstance[].DBInstanceId'

  - engine:
      - sh
      - bash

    source: |
      aliyun rds DescribeSQLCollectorPolicy --DBInstanceId $dbinstanceid --region $region

    matchers:
      - type: word
        words:
          - '"SQLCollectorStatus": "Disabled"'

    extractors:
      - type: dsl
        dsl:
          - 'instance + " PostgreSQL Database Instances SQL Auditing Disabled "'
# digest: 4a0a00473045022100ce7c455a2ed9fdab36bc318389f3676c5b38da1642eb7c681c2298b3f2dcc024022057f0fb86ab309677a3c7e9f5ae172202b612be0712c5368c996c4428df8a4c70:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_postgresql-audit-disabled-postgresql-database-instances-sql-auditing-disabled.yaml`](../../pocs/2025/2025_postgresql-audit-disabled-postgresql-database-instances-sql-auditing-disabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/alibaba/rds/postgresql-audit-disabled.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.1
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/google-cloud-policies/logging-policies-1/bc-google-cloud-110
- https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/Appendix.PostgreSQL.CommonDBATasks.pgaudit.auditing.html
- https://learn.microsoft.com/en-us/azure/postgresql/security/security-audit
- https://medium.com/google-cloud/audit-logs-on-steroids-with-cloud-sql-for-postgresql-and-pgaudit-d1fdf8725faf
- https://neon.com/blog/postgres-logging-vs-pgaudit
- https://supabase.com/docs/guides/database/extensions/pgaudit
- https://www.pythian.com/blog/12-essential-steps-for-a-comprehensive-postgresql-audit
- https://support.icompaas.com/support/solutions/articles/62000233039-6-2-8-ensure-the-cloudsql-enable-pgaudit-database-flag-for-each-cloud-sql-postgresql-instance-is-se
- https://www.tenable.com/audits/items/CIS_Google_Cloud_Platform_v2.0.0_L1.audit:410c4a4cb1098601b8ea55f9cc46d475
