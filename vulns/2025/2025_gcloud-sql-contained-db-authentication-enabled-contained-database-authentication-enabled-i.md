---
title: 'gcloud-sql-contained-db-authentication-enabled: Contained Database Authentication Enabled in SQL Server Database Instances'
cve: ''
severity: 中危
type: ''
vendor: microsoft
product: gcloud sql
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/sql/gcloud-sql-contained-db-authentication-enabled.yaml
biupoc_url: https://poc.biu.life/ti/K6tfiIzRUV63jGj536VaLMqYlXOr08Mh90ngZX2zgrMC0wwWy9rme6D72vRjXODhoED9cJyPoyh7RNpNw5CKXFXIr7XdO-g8qaF6auUBGs6dDvupWvM9dN3b06izXkznTIMxA-HyB1hHeb5m7NoX
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/sql/gcloud-sql-contained-db-authentication-enabled.yaml
- https://cloud-kb.sentinelone.com/sql-contained-database-authentication-enabled
- https://www.tenable.com/audits/items/CIS_Google_Cloud_Platform_v1.2.0_L1.audit:38baceefafef62ea654bd15d86ded3d8
- https://www.binadox.com/blog/binadox-article-disable-contained-database-authentication-flag/
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/CloudSQL/disable-contained-database-authentication-flag.html
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/google-cloud-policies/cloud-sql-policies/bc-gcp-sql-10
- https://learn.microsoft.com/en-us/sql/database-engine/configure-windows/contained-database-authentication-server-configuration-option?view=sql-server-ver17
- https://docs.datadoghq.com/security/default_rules/def-000-gyb/
- https://aquasecurity.github.io/tfsec/v1.6.2/checks/google/sql/no-contained-db-auth/
- https://avd.aquasec.com/misconfig/google/sql/sql-server-contained-database-authentication-flag-disabled/
---

# gcloud-sql-contained-db-authentication-enabled: Contained Database Authentication Enabled in SQL Server Database Instances

> 数据来源：[BiuPoC](https://poc.biu.life/ti/K6tfiIzRUV63jGj536VaLMqYlXOr08Mh90ngZX2zgrMC0wwWy9rme6D72vRjXODhoED9cJyPoyh7RNpNw5CKXFXIr7XdO-g8qaF6auUBGs6dDvupWvM9dN3b06izXkznTIMxA-HyB1hHeb5m7NoX) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：gcloud sql
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that the "contained database authentication" database flag is disabled for your Google Cloud SQL Server database instances. This flag, when enabled, allows databases to contain their authentication and can potentially lead to security vulnerabilities.

## PoC

```yaml
id: gcloud-sql-contained-db-authentication-enabled

info:
  name: Contained Database Authentication Enabled in SQL Server Database Instances
  author: princechaddha
  severity: medium
  description: |
    Ensure that the "contained database authentication" database flag is disabled for your Google Cloud SQL Server database instances. This flag, when enabled, allows databases to contain their authentication and can potentially lead to security vulnerabilities.
  impact: |
    Enabling the "contained database authentication" flag can introduce security risks by allowing databases to manage authentication independently, bypassing centralized security controls.
  remediation: |
    Disable the "contained database authentication" flag in your SQL Server database instance configuration to enhance security and enforce centralized authentication.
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
      gcloud sql instances describe $sqlInstance --project $projectId --format=json | jq -r '.settings.databaseFlags[]? | select(.name=="contained database authentication") | .value // "null"'

    matchers:
      - type: word
        words:
          - 'on'

    extractors:
      - type: dsl
        dsl:
          - '"The contained database authentication flag is enabled for SQL Server instance " + sqlInstance + " in project " + projectId'
# digest: 4b0a004830460221009d7af3ce9bb0c3248c801ba776c3d94a4b60b1f7ac031e8ac0ec07726f637b76022100db7059bad1126aa8dfaf144495d992bd9cfac3635264e239a0f86d7885f50d20:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-sql-contained-db-authentication-enabled-contained-database-authentication-enabled-i.yaml`](../../pocs/2025/2025_gcloud-sql-contained-db-authentication-enabled-contained-database-authentication-enabled-i.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/sql/gcloud-sql-contained-db-authentication-enabled.yaml
- https://cloud-kb.sentinelone.com/sql-contained-database-authentication-enabled
- https://www.tenable.com/audits/items/CIS_Google_Cloud_Platform_v1.2.0_L1.audit:38baceefafef62ea654bd15d86ded3d8
- https://www.binadox.com/blog/binadox-article-disable-contained-database-authentication-flag/
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/CloudSQL/disable-contained-database-authentication-flag.html
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/google-cloud-policies/cloud-sql-policies/bc-gcp-sql-10
- https://learn.microsoft.com/en-us/sql/database-engine/configure-windows/contained-database-authentication-server-configuration-option?view=sql-server-ver17
- https://docs.datadoghq.com/security/default_rules/def-000-gyb/
- https://aquasecurity.github.io/tfsec/v1.6.2/checks/google/sql/no-contained-db-auth/
- https://avd.aquasec.com/misconfig/google/sql/sql-server-contained-database-authentication-flag-disabled/
