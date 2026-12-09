---
title: 'gcloud-sql-skip-show-database-disabled: Skip Show Database Flag Not Enabled for MySQL Instances'
cve: ''
severity: 中危
type: ''
vendor: oracle
product: gcloud sql
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/sql/gcloud-sql-skip-show-database-disabled.yaml
biupoc_url: https://poc.biu.life/ti/zIt1jYpEZ0dIaFPWUhOAxdW9GR_r6EEhPOyFVbLe4lXlG6mQgCUSFQB4AKmLqxsHREMaUdSHSAprhbeWpKzT5XOBRieSddgsLJDm5o9dpW19jOfZ_4oPybYeeSVv06MLjyl6brVWe2Sgg5M
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/sql/gcloud-sql-skip-show-database-disabled.yaml
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/CloudSQL/enable-skip-show-database-flag.html
- https://docs.cloud.google.com/sql/docs/mysql/flags
- https://support.icompaas.com/support/solutions/articles/62000233030-6-1-2-ensure-skip-show-database-database-flag-for-cloud-sql-mysql-instance-is-set-to-on-automate
- https://www.tenable.com/audits/items/CIS_Google_Cloud_Platform_v1.2.0_L1.audit:fca9ac91260b81ad76970d078fd4cded
- https://docs.datadoghq.com/security/default_rules/def-000-ht8/
- https://guides.spectralops.io/docs/d9_gcp_vln_05
- https://www.binadox.com/blog/binadox-article-enable-skip-show-database-flag/
---

# gcloud-sql-skip-show-database-disabled: Skip Show Database Flag Not Enabled for MySQL Instances

> 数据来源：[BiuPoC](https://poc.biu.life/ti/zIt1jYpEZ0dIaFPWUhOAxdW9GR_r6EEhPOyFVbLe4lXlG6mQgCUSFQB4AKmLqxsHREMaUdSHSAprhbeWpKzT5XOBRieSddgsLJDm5o9dpW19jOfZ_4oPybYeeSVv06MLjyl6brVWe2Sgg5M) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：gcloud sql
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that the "skip_show_database" database flag is enabled for your Google Cloud MySQL database instances in order to prevent users from using the SHOW DATABASES statement if they don't have this privilege.

## PoC

```yaml
id: gcloud-sql-skip-show-database-disabled

info:
  name: Skip Show Database Flag Not Enabled for MySQL Instances
  author: princechaddha
  severity: medium
  description: |
    Ensure that the "skip_show_database" database flag is enabled for your Google Cloud MySQL database instances in order to prevent users from using the SHOW DATABASES statement if they don't have this privilege.
  impact: |
    If the "skip_show_database" flag is not enabled, unauthorized users may view a list of all databases, leading to potential data exposure and compliance violations.
  remediation: |
    Enable the "skip_show_database" flag for MySQL database instances in Google Cloud. This can be configured in the database settings under the databaseFlags section or through the gcloud CLI.
  reference:
    - https://cloud.google.com/sql/docs/mysql/configure-database-flags
  tags: cloud,devops,gcp,gcloud,google-cloud-sql,mysql-database,gcp-cloud-config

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
      gcloud sql instances list --project $projectId --filter='DATABASE_VERSION:MYSQL*' --format="json(name)"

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
      gcloud sql instances describe $sqlInstance --format="json(settings.databaseFlags)"

    matchers:
      - type: word
        words:
          - 'off'

    extractors:
      - type: dsl
        dsl:
          - '"Skip Show Database Flag is not enabled for MySQL instance " + sqlInstance + " in project " + projectId'
# digest: 4a0a0047304502210089fc2fe89b0fccb9e84ecc615cab20a30743920c192aecbbf2e5b081f720bae602206ddec899a96358eb9e143d69babb19763cfa5589e04086a0db1847b06eea4d4b:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-sql-skip-show-database-disabled-skip-show-database-flag-not-enabled-for-mysql-insta.yaml`](../../pocs/2025/2025_gcloud-sql-skip-show-database-disabled-skip-show-database-flag-not-enabled-for-mysql-insta.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/sql/gcloud-sql-skip-show-database-disabled.yaml
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/CloudSQL/enable-skip-show-database-flag.html
- https://docs.cloud.google.com/sql/docs/mysql/flags
- https://support.icompaas.com/support/solutions/articles/62000233030-6-1-2-ensure-skip-show-database-database-flag-for-cloud-sql-mysql-instance-is-set-to-on-automate
- https://www.tenable.com/audits/items/CIS_Google_Cloud_Platform_v1.2.0_L1.audit:fca9ac91260b81ad76970d078fd4cded
- https://docs.datadoghq.com/security/default_rules/def-000-ht8/
- https://guides.spectralops.io/docs/d9_gcp_vln_05
- https://www.binadox.com/blog/binadox-article-enable-skip-show-database-flag/
