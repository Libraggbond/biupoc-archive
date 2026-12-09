---
title: 'gcloud-sql-remote-access-enabled: Remote Access Enabled for SQL Server Database Instances'
cve: ''
severity: 高危
type: ''
vendor: microsoft
product: gcloud sql
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/sql/gcloud-sql-remote-access-enabled.yaml
biupoc_url: https://poc.biu.life/ti/gLy_5AFB1Zf7QVYjqIAcsCN6VAUg-IzZOgzq0DdDtOQiePRry8_P6HoWx4vvv_PCBdnFnQQdOS2ol9Vn4IwPcqxb7oLT2f9itfB-RXWeb9AwaSm0gpzGOg1AjzxS6kgpIamtfQ
references:
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/CloudSQL/disable-remote-access-flag.html
- https://www.tenable.com/audits/items/CIS_Google_Cloud_Platform_Foundation_v4.0.0_L1.audit:eac319979a85b4faad0322ec16de5e61
- https://kloudle.com/academy/how-to-disable-the-database-flag-remote-access-for-cloud-sql-on-the-sql-server-instance-in-google-cloud/
- https://www.tenable.com/audits/items/CIS_Google_Cloud_Platform_v3.0.0_L1.audit:2dcc0c03bf371a086b62fb95b0db18ae
- https://docs.cloud.google.com/sql/docs/mysql/use-cloudsql-mcp
- https://cloud.google.com/sql
- https://www.binadox.com/blog/binadox-article-disable-remote-access-flag/
- https://help.vanta.com/en/articles/11647393-cis-gcp-foundations-benchmark
- https://api.lacework.net/ui/documents/GCP_CIS_Foundation_Benchmark_v1.2.0.pdf
- https://docs.cloud.google.com/security-command-center/docs/security-posture-cis-20-template
---

# gcloud-sql-remote-access-enabled: Remote Access Enabled for SQL Server Database Instances

> 数据来源：[BiuPoC](https://poc.biu.life/ti/gLy_5AFB1Zf7QVYjqIAcsCN6VAUg-IzZOgzq0DdDtOQiePRry8_P6HoWx4vvv_PCBdnFnQQdOS2ol9Vn4IwPcqxb7oLT2f9itfB-RXWeb9AwaSm0gpzGOg1AjzxS6kgpIamtfQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：gcloud sql
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that the "remote access" database flag is turned off for your Google Cloud SQL Server database instances. This prevents the execution of stored procedures from local or remote servers on which your SQL Server instances are running, improving security and compliance.

## PoC

```yaml
id: gcloud-sql-remote-access-enabled

info:
  name: Remote Access Enabled for SQL Server Database Instances
  author: princechaddha
  severity: high
  description: |
    Ensure that the "remote access" database flag is turned off for your Google Cloud SQL Server database instances. This prevents the execution of stored procedures from local or remote servers on which your SQL Server instances are running, improving security and compliance.
  impact: |
    Enabling the "remote access" flag for SQL Server database instances can lead to security vulnerabilities, as it allows execution of stored procedures from remote servers. This increases the attack surface of the database.
  remediation: |
    Disable the "remote access" database flag for all SQL Server database instances in Google Cloud Platform. Update the database configuration settings to ensure the flag is turned off.
  reference:
    - https://cloud.google.com/sql/docs/sqlserver/configure-instance-settings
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
      gcloud sql instances describe $sqlInstance --format=json | jq '.settings.databaseFlags // [] | .[] | select(.name=="remote access") | .value'

    matchers:
      - type: word
        words:
          - 'on'

    extractors:
      - type: dsl
        dsl:
          - '"Remote Access is enabled for SQL instance " + sqlInstance + " in project " + projectId'
# digest: 4a0a00473045022100caa3988d8fd3a975f90fd1c7ce714d78cdb0cbaaf62a6ce27e4402b18932d2e002202cd3122442109f5ab45c20051160a900dacf9bd7a23cde8e67dcba57d4bf3e96:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-sql-remote-access-enabled-remote-access-enabled-for-sql-server-database-instances.yaml`](../../pocs/2025/2025_gcloud-sql-remote-access-enabled-remote-access-enabled-for-sql-server-database-instances.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/sql/gcloud-sql-remote-access-enabled.yaml
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/gcp/CloudSQL/disable-remote-access-flag.html
- https://www.tenable.com/audits/items/CIS_Google_Cloud_Platform_Foundation_v4.0.0_L1.audit:eac319979a85b4faad0322ec16de5e61
- https://kloudle.com/academy/how-to-disable-the-database-flag-remote-access-for-cloud-sql-on-the-sql-server-instance-in-google-cloud/
- https://www.tenable.com/audits/items/CIS_Google_Cloud_Platform_v3.0.0_L1.audit:2dcc0c03bf371a086b62fb95b0db18ae
- https://docs.cloud.google.com/sql/docs/mysql/use-cloudsql-mcp
- https://cloud.google.com/sql
- https://www.binadox.com/blog/binadox-article-disable-remote-access-flag/
- https://help.vanta.com/en/articles/11647393-cis-gcp-foundations-benchmark
- https://api.lacework.net/ui/documents/GCP_CIS_Foundation_Benchmark_v1.2.0.pdf
- https://docs.cloud.google.com/security-command-center/docs/security-posture-cis-20-template
