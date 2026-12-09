---
title: 'gcloud-sql-external-scripts-enabled: External Scripts Enabled in SQL Server Database Instances'
cve: ''
severity: 高危
type: ''
vendor: microsoft
product: Google Cloud SQL
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/sql/gcloud-sql-external-scripts-enabled.yaml
biupoc_url: https://poc.biu.life/ti/u71EmuGda80KDO1z37F5fBEoP4qTUfwiAy31ratcs4SY3sI-r4EVS9jvRDUoeuKZrPALTiBYiEWa6_RDKdqu2TH4D_jBueE5wANzknoBCsgtbnycMop-G_XqMfMvZ6B-9iehkGQ
references:
- https://docs.cloud.google.com/sql/docs/sqlserver/flags
- https://www.tenable.com/audits/items/CIS_Google_Cloud_Platform_Foundation_v4.0.0_L1.audit:78722a03cadd837e4e81ebdd2b47122c
- https://orca.security/resources/blog/sql-server-instance-with-external-scripts-enabled-flag-set-to-on/
- https://cyscale.com/cloud-security-wiki/grc-catalog/controls/gcp-external-scripts-enabled-flag-db-sqlserver/
- https://www.binadox.com/blog/binadox-article-disable-external-scripts-enabled-flag/
- https://guides.spectralops.io/docs/d9_gcp_vln_06
- https://gsl.dome9.com/D9.GCP.CAM.09.html
- https://www.tenable.com/audits/items/CIS_Google_Cloud_Platform_v1.2.0_L1.audit:fc96efff82d2dc431c1ac7bbbc8cfa6f
- https://learn.microsoft.com/en-us/sql/database-engine/configure-windows/external-scripts-enabled-server-configuration-option?view=sql-server-ver17
---

# gcloud-sql-external-scripts-enabled: External Scripts Enabled in SQL Server Database Instances

> 数据来源：[BiuPoC](https://poc.biu.life/ti/u71EmuGda80KDO1z37F5fBEoP4qTUfwiAy31ratcs4SY3sI-r4EVS9jvRDUoeuKZrPALTiBYiEWa6_RDKdqu2TH4D_jBueE5wANzknoBCsgtbnycMop-G_XqMfMvZ6B-9iehkGQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Google Cloud SQL
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that the external scripts enabled database flag is turned off for your Google Cloud SQL Server database instances in order to disable the execution of scripts with certain remote language extensions.

## PoC

```yaml
id: gcloud-sql-external-scripts-enabled

info:
  name: External Scripts Enabled in SQL Server Database Instances
  author: princechaddha
  severity: high
  description: |
    Ensure that the external scripts enabled database flag is turned off for your Google Cloud SQL Server database instances in order to disable the execution of scripts with certain remote language extensions.
  impact: |
    Enabling the external scripts enabled flag may expose the database to potential security risks by allowing the execution of external scripts that could exploit vulnerabilities.
  remediation: |
    Disable the external scripts enabled flag in your SQL Server database instance configuration to enhance security and prevent potential misuse of the feature.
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
      gcloud sql instances list --project $projectId --filter='DATABASE_VERSION:SQLSERVER*' --format="json(name)"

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
      gcloud sql instances describe $sqlInstance --project $projectId --format=json | jq '.settings.databaseFlags[]? | select(.name=="external scripts enabled") | .value'

    matchers:
      - type: word
        words:
          - 'on'

    extractors:
      - type: dsl
        dsl:
          - '"The external scripts enabled flag is enabled for SQL Server instance " + sqlInstance + " in project " + projectId'
# digest: 4a0a0047304502205329eb7c7f1f2d7a64551e583f092cbc0a7dac7de8a1f7166e963a508a547781022100d3fc0726dffb036f770b63c8e2dba03c40699b05bd6b4c369b440b4cb054b39e:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-sql-external-scripts-enabled-external-scripts-enabled-in-sql-server-database-instan.yaml`](../../pocs/2025/2025_gcloud-sql-external-scripts-enabled-external-scripts-enabled-in-sql-server-database-instan.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/sql/gcloud-sql-external-scripts-enabled.yaml
- https://docs.cloud.google.com/sql/docs/sqlserver/flags
- https://www.tenable.com/audits/items/CIS_Google_Cloud_Platform_Foundation_v4.0.0_L1.audit:78722a03cadd837e4e81ebdd2b47122c
- https://orca.security/resources/blog/sql-server-instance-with-external-scripts-enabled-flag-set-to-on/
- https://cyscale.com/cloud-security-wiki/grc-catalog/controls/gcp-external-scripts-enabled-flag-db-sqlserver/
- https://www.binadox.com/blog/binadox-article-disable-external-scripts-enabled-flag/
- https://guides.spectralops.io/docs/d9_gcp_vln_06
- https://gsl.dome9.com/D9.GCP.CAM.09.html
- https://www.tenable.com/audits/items/CIS_Google_Cloud_Platform_v1.2.0_L1.audit:fc96efff82d2dc431c1ac7bbbc8cfa6f
- https://learn.microsoft.com/en-us/sql/database-engine/configure-windows/external-scripts-enabled-server-configuration-option?view=sql-server-ver17
