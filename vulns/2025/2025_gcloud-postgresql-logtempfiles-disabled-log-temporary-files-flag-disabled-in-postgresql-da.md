---
title: 'gcloud-postgresql-logtempfiles-disabled: Log Temporary Files Flag Disabled in PostgreSQL Database Instances'
cve: ''
severity: 中危
type: ''
vendor: postgresql
product: gcloud-postgresql
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/sql/gcloud-postgresql-logtempfiles-disabled.yaml
biupoc_url: https://poc.biu.life/ti/b9b9yhCckFoEkuyPZJydWkYjgsPtyVm2Lq-uq5EkjoIBSySMJQ_10DlasTtl3hu_8pbGYTkUN_5lYi8PZyp51SZSoFXb_5gs20ZhQoCGOoycZW3O5Gj_5ULezP-51pxfPH0ggd0fNgFO7o3Rx6SlHbqcMA
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/sql/gcloud-postgresql-logtempfiles-disabled.yaml
- https://cloud-kb.sentinelone.com/migration/postgresql-temp-file-logs-disabled
- https://www.binadox.com/blog/binadox-article-enable-log-temp-files-flag/
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/google-cloud-policies/cloud-sql-policies/bc-gcp-sql-7
- https://guides.spectralops.io/docs/d9_gcp_log_05
- https://cve.imfht.com/poc_detail/cd41f460499a326ed6282e10c33cb62fe1bd5b3f?lang=en
- https://www.tenable.com/audits/items/CIS_Google_Cloud_Platform_v1.2.0_L1.audit:69fa41d8495c08fe957841e182771cc7
- https://avd.aquasec.com/misconfig/google/sql/postgresql-log-temp-files/
- https://docs.cloud.google.com/sql/docs/postgres/flags
- https://orca.security/resources/blog/postgresql-instance-where-log-temp-files-flag-value-isnt-set-to-0/
- https://www.cloudanix.com/misconfig-gcp-gcpsqlmonitoring
---

# gcloud-postgresql-logtempfiles-disabled: Log Temporary Files Flag Disabled in PostgreSQL Database Instances

> 数据来源：[BiuPoC](https://poc.biu.life/ti/b9b9yhCckFoEkuyPZJydWkYjgsPtyVm2Lq-uq5EkjoIBSySMJQ_10DlasTtl3hu_8pbGYTkUN_5lYi8PZyp51SZSoFXb_5gs20ZhQoCGOoycZW3O5Gj_5ULezP-51pxfPH0ggd0fNgFO7o3Rx6SlHbqcMA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：gcloud-postgresql
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that the "log_temp_files" database flag is set to 0 (enabled) for all your Google Cloud PostgreSQL database instances. PostgreSQL database engine can create temporary files for actions such as sorting, hashing, and temporary query results when these operations exceed the amount of memory specified for the "work_mem" setting. Setting "log_temp_files" flag to 0 causes all temporary file information to be logged, while positive configuration values log only files whose size is greater than or equal to the specified number of kilobytes.

## PoC

```yaml
id: gcloud-postgresql-logtempfiles-disabled

info:
  name: Log Temporary Files Flag Disabled in PostgreSQL Database Instances
  author: princechaddha
  severity: medium
  description: |
    Ensure that the "log_temp_files" database flag is set to 0 (enabled) for all your Google Cloud PostgreSQL database instances. PostgreSQL database engine can create temporary files for actions such as sorting, hashing, and temporary query results when these operations exceed the amount of memory specified for the "work_mem" setting. Setting "log_temp_files" flag to 0 causes all temporary file information to be logged, while positive configuration values log only files whose size is greater than or equal to the specified number of kilobytes.
  impact: |
    If the "log_temp_files" flag is not enabled, temporary file operations will not be logged, which may lead to challenges in diagnosing performance issues and compliance tracking.
  remediation: |
    Set the "log_temp_files" database flag to 0 for your PostgreSQL database instances to ensure temporary file operations are logged.
  reference:
    - https://cloud.google.com/sql/docs/postgres/configure-database-flags
  tags: cloud,devops,gcp,google-cloud-sql,gcp-cloud-config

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
      gcloud sql instances describe $sqlInstance --project $projectId --format=json | jq '.settings.databaseFlags // [] | .[] | select(.name=="log_temp_files") | .value'

    matchers:
      - type: word
        words:
          - '-1'

    extractors:
      - type: dsl
        dsl:
          - '"log_temp_files flag is disabled for PostgreSQL instance: " + sqlInstance + " in project: " + projectId'
# digest: 4a0a00473045022100a0ffcec6ceff84578b419f14e98df9c2e73047cb57d5d1315af3acb8be22a90002201c788cb0f3b95b425c7fae823bd70dfadaed4364b82ef15e7b195f4aa5d732b3:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-postgresql-logtempfiles-disabled-log-temporary-files-flag-disabled-in-postgresql-da.yaml`](../../pocs/2025/2025_gcloud-postgresql-logtempfiles-disabled-log-temporary-files-flag-disabled-in-postgresql-da.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/sql/gcloud-postgresql-logtempfiles-disabled.yaml
- https://cloud-kb.sentinelone.com/migration/postgresql-temp-file-logs-disabled
- https://www.binadox.com/blog/binadox-article-enable-log-temp-files-flag/
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/google-cloud-policies/cloud-sql-policies/bc-gcp-sql-7
- https://guides.spectralops.io/docs/d9_gcp_log_05
- https://cve.imfht.com/poc_detail/cd41f460499a326ed6282e10c33cb62fe1bd5b3f?lang=en
- https://www.tenable.com/audits/items/CIS_Google_Cloud_Platform_v1.2.0_L1.audit:69fa41d8495c08fe957841e182771cc7
- https://avd.aquasec.com/misconfig/google/sql/postgresql-log-temp-files/
- https://docs.cloud.google.com/sql/docs/postgres/flags
- https://orca.security/resources/blog/postgresql-instance-where-log-temp-files-flag-value-isnt-set-to-0/
- https://www.cloudanix.com/misconfig-gcp-gcpsqlmonitoring
