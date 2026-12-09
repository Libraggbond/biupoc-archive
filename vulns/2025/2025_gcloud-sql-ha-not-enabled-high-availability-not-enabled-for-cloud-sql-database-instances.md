---
title: 'gcloud-sql-ha-not-enabled: High Availability Not Enabled for Cloud SQL Database Instances'
cve: ''
severity: 高危
type: ''
vendor: ''
product: gcloud sql
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/sql/gcloud-sql-ha-not-enabled.yaml
biupoc_url: https://poc.biu.life/ti/TD-Ayw9LKus2uavKUsRSfPga-_mYsLasZ8fSrBJTSvMnwTD5oZDgRuYCgmRuN7FKoF5w958mef6pe2clTBEaNDktVQr9ulCqGbaGqi_IPT2d6jQzJBodi_P4mprZTdCBoaKZPf2Fs4rx2Q
references:
- https://docs.cloud.google.com/sql/docs/mysql/configure-ha
- https://docs.cloud.google.com/sql/docs/postgres/configure-ha
- https://docs.cloud.google.com/sql/docs/mysql/high-availability
- https://cloud.google.com/sql/docs/sqlserver/configure-ha
- https://stackoverflow.com/questions/58756468/unable-to-set-high-availability-for-cloud-sql
- https://bgiri-gcloud.medium.com/high-availability-ha-for-cloud-sql-in-google-cloud-platform-c5f5219f8ea6
- https://oneuptime.com/blog/post/2026-02-17-how-to-set-up-high-availability-for-a-cloud-sql-instance/view
- https://cloud.google.com/blog/products/databases/understanding-cloud-sql-high-availability
- https://docs.cloud.google.com/sql/docs/mysql/configure-ha#ha-existing
- https://oneuptime.com/blog/post/2026-02-17-how-to-troubleshoot-cloud-sql-high-availability-failover-not-completing-successfully/view
---

# gcloud-sql-ha-not-enabled: High Availability Not Enabled for Cloud SQL Database Instances

> 数据来源：[BiuPoC](https://poc.biu.life/ti/TD-Ayw9LKus2uavKUsRSfPga-_mYsLasZ8fSrBJTSvMnwTD5oZDgRuYCgmRuN7FKoF5w958mef6pe2clTBEaNDktVQr9ulCqGbaGqi_IPT2d6jQzJBodi_P4mprZTdCBoaKZPf2Fs4rx2Q) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：gcloud sql
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that all your production and mission-critical Google Cloud SQL database instances are configured for High Availability (HA) and automatic failover support. Configuring HA ensures database reliability and minimizes downtime in the event of an outage.

## PoC

```yaml
id: gcloud-sql-ha-not-enabled

info:
  name: High Availability Not Enabled for Cloud SQL Database Instances
  author: princechaddha
  severity: high
  description: |
    Ensure that all your production and mission-critical Google Cloud SQL database instances are configured for High Availability (HA) and automatic failover support. Configuring HA ensures database reliability and minimizes downtime in the event of an outage.
  impact: |
    Cloud SQL database instances not configured with High Availability (HA) lack automatic failover support, which can lead to extended downtime and potential data accessibility issues during outages.
  remediation: |
    Update the configuration of your Google Cloud SQL database instances to use High Availability (REGIONAL) instead of the default ZONAL configuration to enable automatic failover and ensure minimal downtime.
  reference:
    - https://cloud.google.com/sql/docs/mysql/high-availability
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
      gcloud sql instances describe $sqlInstance --format="value(settings.availabilityType)"

    matchers:
      - type: word
        words:
          - 'ZONAL'

    extractors:
      - type: dsl
        dsl:
          - '"High Availability is not enabled for Cloud SQL instance: " + sqlInstance + " in project: " + projectId'
# digest: 4a0a00473045022100cef6d0de6fe5a9d8475847fc945466fecf4021c503b8d374ad298135c0bd475c022016568c2cc9e9f13c2d901abb4df36868da9e92523506bbb81cb1a025366d1b62:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-sql-ha-not-enabled-high-availability-not-enabled-for-cloud-sql-database-instances.yaml`](../../pocs/2025/2025_gcloud-sql-ha-not-enabled-high-availability-not-enabled-for-cloud-sql-database-instances.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/sql/gcloud-sql-ha-not-enabled.yaml
- https://docs.cloud.google.com/sql/docs/mysql/configure-ha
- https://docs.cloud.google.com/sql/docs/postgres/configure-ha
- https://docs.cloud.google.com/sql/docs/mysql/high-availability
- https://cloud.google.com/sql/docs/sqlserver/configure-ha
- https://stackoverflow.com/questions/58756468/unable-to-set-high-availability-for-cloud-sql
- https://bgiri-gcloud.medium.com/high-availability-ha-for-cloud-sql-in-google-cloud-platform-c5f5219f8ea6
- https://oneuptime.com/blog/post/2026-02-17-how-to-set-up-high-availability-for-a-cloud-sql-instance/view
- https://cloud.google.com/blog/products/databases/understanding-cloud-sql-high-availability
- https://docs.cloud.google.com/sql/docs/mysql/configure-ha#ha-existing
- https://oneuptime.com/blog/post/2026-02-17-how-to-troubleshoot-cloud-sql-high-availability-failover-not-completing-successfully/view
