---
title: 'gcloud-mysql-slowquerylog-disabled: Slow Query Log Disabled for MySQL Database Servers'
cve: ''
severity: 中危
type: ''
vendor: oracle
product: gcloud mysql slow query log disabled
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/sql/gcloud-mysql-slowquerylog-disabled.yaml
biupoc_url: https://poc.biu.life/ti/e9iGuBH3bPIINAbwPcp3KpNy78RUSE3LijCZtrKLlNIQ9xbewOWMnbyI3nhxEnPnjIdxFK4MuVvys_KAk6o3hPe79e0tgHICI6gmdzc5rF8RCMM1_0TP4LSevTd0siCeKzHMyg
references:
- https://oneuptime.com/blog/post/2026-02-17-how-to-enable-and-analyze-slow-query-logs-in-cloud-sql-mysql/view
- https://docs.cloud.google.com/sql/docs/mysql/diagnose-issues
- https://cloud.google.com/blog/products/management-tools/spot-slow-mysql-queries-fast-with-stackdriver-monitoring/
- http://nuclei-templates.com/vulnerability/http/cves/2020/cve-2020-35234/
- https://lantern.splunk.com/Observability_Use_Cases/Optimize_Performance/Reviewing_GCP_CloudSQL_slow_query_logs
---

# gcloud-mysql-slowquerylog-disabled: Slow Query Log Disabled for MySQL Database Servers

> 数据来源：[BiuPoC](https://poc.biu.life/ti/e9iGuBH3bPIINAbwPcp3KpNy78RUSE3LijCZtrKLlNIQ9xbewOWMnbyI3nhxEnPnjIdxFK4MuVvys_KAk6o3hPe79e0tgHICI6gmdzc5rF8RCMM1_0TP4LSevTd0siCeKzHMyg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：gcloud mysql slow query log disabled
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that the "slow_query_log" database flag is enabled for your Google Cloud MySQL database instances in order to simplify the task of finding inefficient or time-consuming SQL queries for your MySQL databases. By default, the "slow_query_log" database flag is not enabled for Google Cloud MySQL instances.

## PoC

```yaml
id: gcloud-mysql-slowquerylog-disabled

info:
  name: Slow Query Log Disabled for MySQL Database Servers
  author: princechaddha
  severity: medium
  description: |
    Ensure that the "slow_query_log" database flag is enabled for your Google Cloud MySQL database instances in order to simplify the task of finding inefficient or time-consuming SQL queries for your MySQL databases. By default, the "slow_query_log" database flag is not enabled for Google Cloud MySQL instances.
  impact: |
    Disabling the "slow_query_log" flag makes it difficult to identify and optimize slow or inefficient queries, leading to potential database performance degradation and increased costs.
  remediation: |
    Enable the "slow_query_log" flag for MySQL database instances in Google Cloud to log and analyze slow SQL queries, improving database performance and query efficiency.
  reference:
    - https://cloud.google.com/sql/docs/mysql/flags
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
          - '"off"'

    extractors:
      - type: dsl
        dsl:
          - '"The slow_query_log flag is disabled for MySQL instance " + sqlInstance + " in project: " + projectId'
# digest: 4b0a00483046022100eb78291b41ea2f879e552fa25529ad0f08acb058886f58f7e74d6651ea30adb2022100de422242a42aab853344d17fccff4a7d4d1984f00635654e3bfd01d8923971c3:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-mysql-slowquerylog-disabled-slow-query-log-disabled-for-mysql-database-servers.yaml`](../../pocs/2025/2025_gcloud-mysql-slowquerylog-disabled-slow-query-log-disabled-for-mysql-database-servers.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/sql/gcloud-mysql-slowquerylog-disabled.yaml
- https://oneuptime.com/blog/post/2026-02-17-how-to-enable-and-analyze-slow-query-logs-in-cloud-sql-mysql/view
- https://docs.cloud.google.com/sql/docs/mysql/diagnose-issues
- https://cloud.google.com/blog/products/management-tools/spot-slow-mysql-queries-fast-with-stackdriver-monitoring/
- http://nuclei-templates.com/vulnerability/http/cves/2020/cve-2020-35234/
- https://lantern.splunk.com/Observability_Use_Cases/Optimize_Performance/Reviewing_GCP_CloudSQL_slow_query_logs
