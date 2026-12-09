---
title: 'azure-sql-delete-db-unalerted: Azure SQL Delete Database Alert Not Configured'
cve: ''
severity: 高危
type: ''
vendor: microsoft
product: Azure SQL
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/activitylog/azure-sql-delete-db-unalerted.yaml
biupoc_url: https://poc.biu.life/ti/svK2CAwtQjZDqdvGlnHRvj1RTP1N8-hMUVpJgXk6q4vjffL8YQD3nR3ohBS_8BGR-ZJ4KvpX_m_mZj_U3iZ8NLdIl6QKfGDm72VxXEYmkMNEDE94NqnhQL5DvHs
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/activitylog/azure-sql-delete-db-unalerted.yaml
- https://www.sqlshack.com/azure-alerts-for-creating-modifying-and-deleting-azure-sql-databases/
- https://www.binadox.com/blog/binadox-article-delete-sql-database-alert-in-use/
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://cve.imfht.com/poc_detail/699769a1156d27a1ac99519d5f262de3c67860ae?lang=en
- https://learn.microsoft.com/en-us/azure/azure-sql/database/alerts-create?view=azuresql
---

# azure-sql-delete-db-unalerted: Azure SQL Delete Database Alert Not Configured

> 数据来源：[BiuPoC](https://poc.biu.life/ti/svK2CAwtQjZDqdvGlnHRvj1RTP1N8-hMUVpJgXk6q4vjffL8YQD3nR3ohBS_8BGR-ZJ4KvpX_m_mZj_U3iZ8NLdIl6QKfGDm72VxXEYmkMNEDE94NqnhQL5DvHs) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Azure SQL
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that a Microsoft Azure activity log alert is fired whenever a "Delete Azure SQL Database" event is triggered within your cloud account. An Azure activity log alert fires each time the action event that matches the condition specified in the alert configuration is triggered. The alert condition that this conformity rule searches for is "Whenever the Activity Log has an event with Category='Administrative', Signal name='Delete Azure SQL Database (Microsoft.Sql/servers/databases)'".

## PoC

```yaml
id: azure-sql-delete-db-unalerted
info:
  name: Azure SQL Delete Database Alert Not Configured
  author: princechaddha
  severity: high
  description: |
    Ensure that a Microsoft Azure activity log alert is fired whenever a "Delete Azure SQL Database" event is triggered within your cloud account. An Azure activity log alert fires each time the action event that matches the condition specified in the alert configuration is triggered. The alert condition that this conformity rule searches for is "Whenever the Activity Log has an event with Category='Administrative', Signal name='Delete Azure SQL Database (Microsoft.Sql/servers/databases)'".
  impact: |
    Failing to monitor and alert on "Delete Azure SQL Database" events can lead to unauthorized or unnoticed deletions, posing a significant risk to data integrity and compliance.
  remediation: |
    Configure alert rules to monitor and notify on "Delete Azure SQL Database" events by setting the alert condition to "Microsoft.Sql/servers/databases/delete" and ensuring an action group is configured to handle the alert.
  reference:
    - https://docs.microsoft.com/en-us/azure/azure-monitor/platform/alerts-activity-log
  tags: cloud,devops,azure,microsoft,sql-database,azure-cloud-config

flow: |
  code(1);
  for (let AlertData of iterate(template.alertList)) {
    set("id", AlertData);
    code(2);
  }

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: |
      az monitor activity-log alert list --output json --query '[?(enabled==`true`)].id'

    extractors:
      - type: json
        name: alertList
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
      az monitor activity-log alert show --ids "$id" --query 'condition'

    matchers-condition: and
    matchers:
      - type: word
        words:
          - '"field": "operationName"'

      - type: word
        words:
          - "Microsoft.Sql/servers/databases/delete"
        negative: true

    extractors:
      - type: dsl
        dsl:
          - 'id + " does not have the correct alert configuration for Delete Azure SQL Database events"'
# digest: 4a0a00473045022100e805371df4e9d545b1f293b174d7670ed9a49d5d8e5e40287955e6290fd5bd4e022018cf808ff19d900b9c4060454dc82274db0faae79907e2ef2f36f82e9f0697ee:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-sql-delete-db-unalerted-azure-sql-delete-database-alert-not-configured.yaml`](../../pocs/2025/2025_azure-sql-delete-db-unalerted-azure-sql-delete-database-alert-not-configured.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/activitylog/azure-sql-delete-db-unalerted.yaml
- https://www.sqlshack.com/azure-alerts-for-creating-modifying-and-deleting-azure-sql-databases/
- https://www.binadox.com/blog/binadox-article-delete-sql-database-alert-in-use/
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://cve.imfht.com/poc_detail/699769a1156d27a1ac99519d5f262de3c67860ae?lang=en
- https://learn.microsoft.com/en-us/azure/azure-sql/database/alerts-create?view=azuresql
