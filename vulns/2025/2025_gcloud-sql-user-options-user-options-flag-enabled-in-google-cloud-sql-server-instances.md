---
title: 'gcloud-sql-user-options: User Options Flag Enabled in Google Cloud SQL Server Instances'
cve: ''
severity: 中危
type: ''
vendor: microsoft
product: gcloud-sql-user-options
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/sql/gcloud-sql-user-options.yaml
biupoc_url: https://poc.biu.life/ti/cgfkJtHVGxxd4y2j59l7_ZBwJrOmObmQJbf58YQFja7ymOdMBxzxHhCGDxHXxcLDjyLqf1W75YC0k381aDoXfjJINWkFYZuQH8HhXFfHkWcybYzqofdh-8oBC7gu1tFQLoZaz0X1
references:
- https://docs.cloud.google.com/sql/docs/sqlserver/flags
- https://www.tenable.com/audits/items/CIS_Google_Cloud_Platform_v1.2.0_L1.audit:5892d7f7b4174191f8b5d311bd0d3e0c
- https://cyscale.com/cloud-security-wiki/grc-catalog/controls/gcp-user-options-flag-db-sqlserver/
- https://support.icompaas.com/support/solutions/articles/62000233043-6-3-4-ensure-user-options-database-flag-for-cloud-sql-sql-server-instance-is-not-configured-automa
- https://guides.spectralops.io/docs/d9_gcp_vln_10
- https://cve.imfht.com/poc_detail/8ff94fa576672fce88bacb26ecae7d9671bd1655
- https://cloud.google.com/blog/topics/developers-practitioners/cloud-sql-sql-server-database-administration-best-practices
---

# gcloud-sql-user-options: User Options Flag Enabled in Google Cloud SQL Server Instances

> 数据来源：[BiuPoC](https://poc.biu.life/ti/cgfkJtHVGxxd4y2j59l7_ZBwJrOmObmQJbf58YQFja7ymOdMBxzxHhCGDxHXxcLDjyLqf1W75YC0k381aDoXfjJINWkFYZuQH8HhXFfHkWcybYzqofdh-8oBC7gu1tFQLoZaz0X1) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：gcloud-sql-user-options
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checks if the "user options" database flag is configured for Google Cloud SQL Server instances, which can define global defaults for all database users.

## PoC

```yaml
id: gcloud-sql-user-options

info:
  name: User Options Flag Enabled in Google Cloud SQL Server Instances
  author: princechaddha
  severity: medium
  description: |
    Checks if the "user options" database flag is configured for Google Cloud SQL Server instances, which can define global defaults for all database users.
  impact: |
    Configuring the "user options" database flag can lead to unintended global defaults for all database users, potentially causing performance issues or undesired behavior.
  remediation: |
    Disable the "user options" database flag for your Google Cloud SQL Server instances to avoid global defaults for all database users.
  reference:
    - https://cloud.google.com/sql/docs/sqlserver/configure-database-flags
  tags: cloud,devops,gcp,gcloud,google-cloud-sql,sql-database-flags,gcp-cloud-config

flow: |
  code(1)
  for(let projectId of iterate(template.projectIds)){
    set("projectId", projectId)
    code(2)
    for(let sqlInstance of iterate(template.sqlInstances)){
      set("sqlInstance", sqlInstance)
      code(3)
    }}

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
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
      gcloud sql instances describe $sqlInstance --format=json | jq '.settings.databaseFlags // [] | map(select(.name == "user options")) | .[].value'

    matchers:
      - type: regex
        regex:
          - '^(?:100|[1-9][0-9]?)$'

    extractors:
      - type: dsl
        dsl:
          - '"The user options database flag is enabled for the SQL Server instance " + sqlInstance + " in project " + projectId + "."'
# digest: 490a0046304402203c01857319c55cdc041ae74ddabc606fb98272b5ee6587a17d4650a8a380bc8c02205286226ff88c4459f48beb977f4c2d228b79f3948431dfce05b9aa38fabc68a4:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-sql-user-options-user-options-flag-enabled-in-google-cloud-sql-server-instances.yaml`](../../pocs/2025/2025_gcloud-sql-user-options-user-options-flag-enabled-in-google-cloud-sql-server-instances.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/sql/gcloud-sql-user-options.yaml
- https://docs.cloud.google.com/sql/docs/sqlserver/flags
- https://www.tenable.com/audits/items/CIS_Google_Cloud_Platform_v1.2.0_L1.audit:5892d7f7b4174191f8b5d311bd0d3e0c
- https://cyscale.com/cloud-security-wiki/grc-catalog/controls/gcp-user-options-flag-db-sqlserver/
- https://support.icompaas.com/support/solutions/articles/62000233043-6-3-4-ensure-user-options-database-flag-for-cloud-sql-sql-server-instance-is-not-configured-automa
- https://guides.spectralops.io/docs/d9_gcp_vln_10
- https://cve.imfht.com/poc_detail/8ff94fa576672fce88bacb26ecae7d9671bd1655
- https://cloud.google.com/blog/topics/developers-practitioners/cloud-sql-sql-server-database-administration-best-practices
