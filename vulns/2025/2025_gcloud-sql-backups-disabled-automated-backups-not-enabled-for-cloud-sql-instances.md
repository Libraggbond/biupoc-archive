---
title: 'gcloud-sql-backups-disabled: Automated Backups Not Enabled for Cloud SQL Instances'
cve: ''
severity: 中危
type: ''
vendor: ''
product: gcloud sql
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/sql/gcloud-sql-backups-disabled.yaml
biupoc_url: https://poc.biu.life/ti/UvZ9JqL2VzXNAUFA_PD_aAs0303s8vJhTDoO6xB_eh6g-qE2HZkXA_P0yV8V5SK3zbstSNQSedjak81MgjxB3DKE8wD0HFmVHY5C9f5aLyeXy_aYBiAE8qpz39LE8VQm
references:
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/CloudSQL/enable-automated-backups.html
- https://docs.cloud.google.com/sql/docs/mysql/backup-recovery/backups
- https://github.com/aquasecurity/cloud-security-remediation-guides/blob/master/en/google/sql/db-automated-backups.md
- https://cloud-kb.sentinelone.com/sql-automated-backups-disabled
- https://www.tenable.com/audits/items/CIS_Google_Cloud_Platform_v1.2.0_L1.audit:7c7743bbe5fac987641846f6a04c34c9
- https://cve.imfht.com/poc_detail/974f4ef87888ee138572c79d11c297d62db3531b
- https://docs.cloud.google.com/sql/docs/postgres/backup-recovery/manage-standard-backups
- https://cloud.google.com/blog/products/databases/introducing-enhanced-backups-for-cloud-sql
---

# gcloud-sql-backups-disabled: Automated Backups Not Enabled for Cloud SQL Instances

> 数据来源：[BiuPoC](https://poc.biu.life/ti/UvZ9JqL2VzXNAUFA_PD_aAs0303s8vJhTDoO6xB_eh6g-qE2HZkXA_P0yV8V5SK3zbstSNQSedjak81MgjxB3DKE8wD0HFmVHY5C9f5aLyeXy_aYBiAE8qpz39LE8VQm) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：gcloud sql
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that automated (scheduled) backups are created for all Cloud SQL database instances available within your Google Cloud Platform (GCP) account, in order to protect against data deletion and/or data corruption.

## PoC

```yaml
id: gcloud-sql-backups-disabled

info:
  name: Automated Backups Not Enabled for Cloud SQL Instances
  author: princechaddha
  severity: medium
  description: |
    Ensure that automated (scheduled) backups are created for all Cloud SQL database instances available within your Google Cloud Platform (GCP) account, in order to protect against data deletion and/or data corruption.
  impact: |
    If automated backups are not enabled, there is a risk of data loss or corruption with no way to recover the lost or damaged data, potentially affecting business continuity and compliance requirements.
  remediation: |
    Enable automated backups for all Cloud SQL database instances in your GCP account to ensure regular backups are taken to safeguard against data issues.
  reference:
    - https://cloud.google.com/sql/docs/mysql/backup-recovery/backups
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
      gcloud sql instances list --project $projectId --format="json(name)"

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
      gcloud sql instances describe $sqlInstance --format="value(settings.backupConfiguration.enabled)"

    matchers:
      - type: word
        words:
          - 'False'

    extractors:
      - type: dsl
        dsl:
          - '"Automated backups are not enabled for SQL Instance: " + sqlInstance + " in project: " + projectId'
# digest: 4a0a00473045022045903971424b944ef4a306c915ccff4cdd35641fec7cb7a7757ea8e3f57eb813022100d8e5008193767daf63120bb731228c1d6f6ef9df8aac50e58085781f80971837:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-sql-backups-disabled-automated-backups-not-enabled-for-cloud-sql-instances.yaml`](../../pocs/2025/2025_gcloud-sql-backups-disabled-automated-backups-not-enabled-for-cloud-sql-instances.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/sql/gcloud-sql-backups-disabled.yaml
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/CloudSQL/enable-automated-backups.html
- https://docs.cloud.google.com/sql/docs/mysql/backup-recovery/backups
- https://github.com/aquasecurity/cloud-security-remediation-guides/blob/master/en/google/sql/db-automated-backups.md
- https://cloud-kb.sentinelone.com/sql-automated-backups-disabled
- https://www.tenable.com/audits/items/CIS_Google_Cloud_Platform_v1.2.0_L1.audit:7c7743bbe5fac987641846f6a04c34c9
- https://cve.imfht.com/poc_detail/974f4ef87888ee138572c79d11c297d62db3531b
- https://docs.cloud.google.com/sql/docs/postgres/backup-recovery/manage-standard-backups
- https://cloud.google.com/blog/products/databases/introducing-enhanced-backups-for-cloud-sql
