---
title: 'azure-sql-database-rename-unalerted: Azure SQL Database Rename Alert Not Configured'
cve: ''
severity: 高危
type: ''
vendor: microsoft
product: Azure SQL Database
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/activitylog/azure-sql-database-rename-unalerted.yaml
biupoc_url: https://poc.biu.life/ti/6ElGWHEBZByUGXMnUrjutLdQ7PIeLSi8cMGppDXeWTdaE_gjtdGIZahmU97YViyiQ6mHGpQ9NvoLpNprNcdbUSNz8ZZMr0rRv8_d6D1g1J6Sz9F6Cfy-8yUwWXlikA
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://www.binadox.com/blog/binadox-article-rename-sql-database-alert-in-use/
- https://docs.datadoghq.com/security/default_rules/ad4-3d5-45c/
- https://learn.microsoft.com/en-us/answers/questions/2258209/rename-sql-database-in-azure
- https://learn.microsoft.com/en-us/sql/relational-databases/databases/rename-a-database?view=sql-server-ver17
- https://www.michaelcrump.net/azure-tips-and-tricks146/
- https://stackoverflow.com/questions/7711306/rename-sql-azure-database
---

# azure-sql-database-rename-unalerted: Azure SQL Database Rename Alert Not Configured

> 数据来源：[BiuPoC](https://poc.biu.life/ti/6ElGWHEBZByUGXMnUrjutLdQ7PIeLSi8cMGppDXeWTdaE_gjtdGIZahmU97YViyiQ6mHGpQ9NvoLpNprNcdbUSNz8ZZMr0rRv8_d6D1g1J6Sz9F6Cfy-8yUwWXlikA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Azure SQL Database
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that an Azure activity log alert is fired whenever "Rename Azure SQL Database" events are triggered within your Microsoft Azure cloud account. Activity log alerts get triggered when a new activity log event that matches the condition specified in the alert configuration occurs. For this conformity rule, the matched condition is "Whenever the Activity Log has an event with Category='Administrative', Signal name='Rename Azure SQL Database (servers/databases)'".

## PoC

```yaml
id: azure-sql-database-rename-unalerted
info:
  name: Azure SQL Database Rename Alert Not Configured
  author: princechaddha
  severity: high
  description: |
    Ensure that an Azure activity log alert is fired whenever "Rename Azure SQL Database" events are triggered within your Microsoft Azure cloud account. Activity log alerts get triggered when a new activity log event that matches the condition specified in the alert configuration occurs. For this conformity rule, the matched condition is "Whenever the Activity Log has an event with Category='Administrative', Signal name='Rename Azure SQL Database (servers/databases)'".
  impact: |
    If no alert is configured to monitor SQL Database rename events, unauthorized or unintended database renames might go unnoticed, potentially leading to security breaches or data inconsistencies.
  remediation: |
    Ensure alert rules are properly configured to monitor and notify on "Rename Azure SQL Database" events by setting the alert condition to "Microsoft.Sql/servers/databases/move/action" and ensuring that an action group is attached to manage notifications.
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
          - "Microsoft.Sql/servers/databases/move/action"
        negative: true

    extractors:
      - type: dsl
        dsl:
          - 'id + " does not have the correct alert configuration for Rename Azure SQL Database events"'
# digest: 490a0046304402207581c55930838bc48ed9520121905a53125cfb5a8779ab404eb06edd31a580ec02203c32edbbb818726fba8ecfb4a2e254cdf90bfce0e1220a388273dfc701d8d836:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-sql-database-rename-unalerted-azure-sql-database-rename-alert-not-configured.yaml`](../../pocs/2025/2025_azure-sql-database-rename-unalerted-azure-sql-database-rename-alert-not-configured.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/activitylog/azure-sql-database-rename-unalerted.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://www.binadox.com/blog/binadox-article-rename-sql-database-alert-in-use/
- https://docs.datadoghq.com/security/default_rules/ad4-3d5-45c/
- https://learn.microsoft.com/en-us/answers/questions/2258209/rename-sql-database-in-azure
- https://learn.microsoft.com/en-us/sql/relational-databases/databases/rename-a-database?view=sql-server-ver17
- https://www.michaelcrump.net/azure-tips-and-tricks146/
- https://stackoverflow.com/questions/7711306/rename-sql-azure-database
