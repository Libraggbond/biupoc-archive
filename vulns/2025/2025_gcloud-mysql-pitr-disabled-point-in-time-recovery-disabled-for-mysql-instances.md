---
title: 'gcloud-mysql-pitr-disabled: Point-in-Time Recovery Disabled for MySQL Instances'
cve: ''
severity: 中危
type: ''
vendor: oracle
product: gcloudmysqlpitrdisabled
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/sql/gcloud-mysql-pitr-disabled.yaml
biupoc_url: https://poc.biu.life/ti/aK7hRY6gKlVwygMAhQgXrXoeyAvZA-W5y8pmNrTT4OTmSgDCZGdrrpKAUb4kg4LSEBg1yk-Ut4EOrhm7xAMV8oaM-cVLaT_UM7Qr8ZjBhkhRc7WTkiLULtnedwEn-nsnAU8
references:
- https://cve.imfht.com/poc_detail/b9e10ef8796a07f37e941ce7df00abe3c26674c7
- https://docs.cloud.google.com/sql/docs/mysql/backup-recovery/configure-pitr
- https://docs.cloud.google.com/sql/docs/mysql/backup-recovery/pitr
- https://www.binadox.com/blog/binadox-article-enable-pitr/
- https://guides.spectralops.io/docs/d9_gcp_dr_02
- https://cloud.google.com/sql/docs/mysql/backup-recovery/configure-pitr
---

# gcloud-mysql-pitr-disabled: Point-in-Time Recovery Disabled for MySQL Instances

> 数据来源：[BiuPoC](https://poc.biu.life/ti/aK7hRY6gKlVwygMAhQgXrXoeyAvZA-W5y8pmNrTT4OTmSgDCZGdrrpKAUb4kg4LSEBg1yk-Ut4EOrhm7xAMV8oaM-cVLaT_UM7Qr8ZjBhkhRc7WTkiLULtnedwEn-nsnAU8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：gcloudmysqlpitrdisabled
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that the Point-in-Time Recovery (PITR) feature is enabled for all MySQL database instances deployed within your Google Cloud Platform (GCP) account. This feature allows you to recover data from a specific point in time at a minimal cost. Automated backups and binary logging must be enabled for your MySQL database instances to use PITR.

## PoC

```yaml
id: gcloud-mysql-pitr-disabled

info:
  name: Point-in-Time Recovery Disabled for MySQL Instances
  author: princechaddha
  severity: medium
  description: |
    Ensure that the Point-in-Time Recovery (PITR) feature is enabled for all MySQL database instances deployed within your Google Cloud Platform (GCP) account. This feature allows you to recover data from a specific point in time at a minimal cost. Automated backups and binary logging must be enabled for your MySQL database instances to use PITR.
  impact: |
    If Point-in-Time Recovery is not enabled, you may lose critical data and have limited options for data recovery during incidents.
  remediation: |
    Enable binary logging and configure automated backups for your MySQL database instances to ensure that the PITR feature is enabled.
  reference:
    - https://cloud.google.com/sql/docs/mysql/backup-recovery/pitr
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
      gcloud sql instances list --project $projectId --filter="DATABASE_VERSION:MYSQL*" --format="json(name)"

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
      gcloud sql instances describe $sqlInstance --project $projectId --format="value(settings.backupConfiguration.binaryLogEnabled)"

    matchers:
      - type: word
        words:
          - 'False'

    extractors:
      - type: dsl
        dsl:
          - '"Point-in-Time Recovery is not enabled for MySQL instance " + sqlInstance + " in project " + projectId'
# digest: 490a0046304402200505f07be66b15ebbc8f72e56a15e3daa3e447c89934f44e6a42ac58b655d2e202202f66f3d1659586095ab50f90084d4c38d834fea05c02b1978129fe2f21a195bf:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-mysql-pitr-disabled-point-in-time-recovery-disabled-for-mysql-instances.yaml`](../../pocs/2025/2025_gcloud-mysql-pitr-disabled-point-in-time-recovery-disabled-for-mysql-instances.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/sql/gcloud-mysql-pitr-disabled.yaml
- https://cve.imfht.com/poc_detail/b9e10ef8796a07f37e941ce7df00abe3c26674c7
- https://docs.cloud.google.com/sql/docs/mysql/backup-recovery/configure-pitr
- https://docs.cloud.google.com/sql/docs/mysql/backup-recovery/pitr
- https://www.binadox.com/blog/binadox-article-enable-pitr/
- https://guides.spectralops.io/docs/d9_gcp_dr_02
- https://cloud.google.com/sql/docs/mysql/backup-recovery/configure-pitr
