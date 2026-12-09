---
title: 'azure-sql-db-update-unalerted: Azure SQL Database Create/Update Alert Not Configured'
cve: ''
severity: 高危
type: ''
vendor: microsoft
product: Azure SQL Database
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/activitylog/azure-sql-db-update-unalerted.yaml
biupoc_url: https://poc.biu.life/ti/zg_31e3nrbIj3EUXhUpccagwBdr9UntUyZ6j3XBUBwEn-Y3EK00QRABZkczbUUpsCnXDd_s5KKqGZI7eo5KT-JffNoRnUdYUO7s07sOycYOlDvXfIKy0tT01Xj892__RbS5C
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/activitylog/azure-sql-db-update-unalerted.yaml
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/ActivityLog/create-update-sql-database-alert-in-use.html
- https://learn.microsoft.com/en-us/azure/azure-sql/database/alerts-create?view=azuresql
- https://www.sqlshack.com/azure-alerts-for-creating-modifying-and-deleting-azure-sql-databases/
- https://docs.datadoghq.com/security/default_rules/k11-j84-lw1/
- https://techcommunity.microsoft.com/blog/azuredbsupport/setup-alert-for-azure-sql-db-database-status/4497444
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
---

# azure-sql-db-update-unalerted: Azure SQL Database Create/Update Alert Not Configured

> 数据来源：[BiuPoC](https://poc.biu.life/ti/zg_31e3nrbIj3EUXhUpccagwBdr9UntUyZ6j3XBUBwEn-Y3EK00QRABZkczbUUpsCnXDd_s5KKqGZI7eo5KT-JffNoRnUdYUO7s07sOycYOlDvXfIKy0tT01Xj892__RbS5C) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Azure SQL Database
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that an Azure activity log alert is fired whenever "Create/Update Azure SQL Database" events are triggered within your Microsoft Azure cloud account. Activity log alerts get triggered when a new activity log event that matches the condition specified in the alert configuration occurs. For this conformity rule, the matched condition is "Whenever the Activity Log has an event with Category='Administrative', Signal name='Create/Update Azure SQL Database (servers/databases)'".

## PoC

```yaml
id: azure-sql-db-update-unalerted
info:
  name: Azure SQL Database Create/Update Alert Not Configured
  author: princechaddha
  severity: high
  description: |
    Ensure that an Azure activity log alert is fired whenever "Create/Update Azure SQL Database" events are triggered within your Microsoft Azure cloud account. Activity log alerts get triggered when a new activity log event that matches the condition specified in the alert configuration occurs. For this conformity rule, the matched condition is "Whenever the Activity Log has an event with Category='Administrative', Signal name='Create/Update Azure SQL Database (servers/databases)'".
  impact: |
    Not configuring alerts for monitoring "Create or Update Azure SQL Database" events can allow unauthorized changes to go unnoticed, potentially leading to data loss or security breaches.
  remediation: |
    Configure Azure activity log alerts to monitor and notify on "Create or Update Azure SQL Database" events by setting the alert condition to "Microsoft.Sql/servers/databases/write" and ensuring that an action group is attached to manage notifications.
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
          - "Microsoft.Sql/servers/databases/write"
        negative: true

    extractors:
      - type: dsl
        dsl:
          - 'id + " does not have the correct alert configuration for Create/Update Azure SQL Database events"'
# digest: 490a0046304402201f15453014d8699a5ee3c8b920011d2554d6e6329c34cd83472df04eebfcf7be02200b6cee1061b2232ae4a215c50b4c25684ca8dc616bdea95f1fb19c5bc297820b:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-sql-db-update-unalerted-azure-sql-database-create-update-alert-not-configured.yaml`](../../pocs/2025/2025_azure-sql-db-update-unalerted-azure-sql-database-create-update-alert-not-configured.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/activitylog/azure-sql-db-update-unalerted.yaml
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/ActivityLog/create-update-sql-database-alert-in-use.html
- https://learn.microsoft.com/en-us/azure/azure-sql/database/alerts-create?view=azuresql
- https://www.sqlshack.com/azure-alerts-for-creating-modifying-and-deleting-azure-sql-databases/
- https://docs.datadoghq.com/security/default_rules/k11-j84-lw1/
- https://techcommunity.microsoft.com/blog/azuredbsupport/setup-alert-for-azure-sql-db-database-status/4497444
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
