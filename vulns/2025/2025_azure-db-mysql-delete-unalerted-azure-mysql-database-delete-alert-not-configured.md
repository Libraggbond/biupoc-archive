---
title: 'azure-db-mysql-delete-unalerted: Azure MySQL Database Delete Alert Not Configured'
cve: ''
severity: 高危
type: ''
vendor: microsoft
product: Azure DB MySQL
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/activitylog/azure-db-mysql-delete-unalerted.yaml
biupoc_url: https://poc.biu.life/ti/KJXZNbKqS0fz8JSjNhTBomOgrw2R5UyBmJfXRdt0OuOw7uFF_s-y-g1i8pWnVJEROxwaeVF1kJghXhlS9qV9vCmSx0ZGqYhhcMM1IbpBhyxz4MrABW-nfq7pwwPUKfK8kA
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/activitylog/azure-db-mysql-delete-unalerted.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/ActivityLog/delete-my-sql-database-alert-in-use.html
- https://www.binadox.com/blog/binadox-article-delete-my-sql-database-alert-in-use/
- https://docs.datadoghq.com/security/default_rules/kl4-bv9-4rt/
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
---

# azure-db-mysql-delete-unalerted: Azure MySQL Database Delete Alert Not Configured

> 数据来源：[BiuPoC](https://poc.biu.life/ti/KJXZNbKqS0fz8JSjNhTBomOgrw2R5UyBmJfXRdt0OuOw7uFF_s-y-g1i8pWnVJEROxwaeVF1kJghXhlS9qV9vCmSx0ZGqYhhcMM1IbpBhyxz4MrABW-nfq7pwwPUKfK8kA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Azure DB MySQL
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that a Microsoft Azure activity log alert is fired whenever a "Delete MySQL Database" event is triggered within your cloud account. An Azure activity log alert fires each time the action event that matches the condition specified in the alert configuration is triggered. The alert condition that this conformity rule checks for is "Whenever the Activity Log has an event with Category='Administrative', Signal name='Delete MySQL Database (servers/databases)'"

## PoC

```yaml
id: azure-db-mysql-delete-unalerted
info:
  name: Azure MySQL Database Delete Alert Not Configured
  author: princechaddha
  severity: high
  description: |
    Ensure that a Microsoft Azure activity log alert is fired whenever a "Delete MySQL Database" event is triggered within your cloud account. An Azure activity log alert fires each time the action event that matches the condition specified in the alert configuration is triggered. The alert condition that this conformity rule checks for is "Whenever the Activity Log has an event with Category='Administrative', Signal name='Delete MySQL Database (servers/databases)'"
  impact: |
    Failing to configure alerts for "Delete MySQL Database" events can allow unauthorized or accidental deletions to go unnoticed, potentially leading to significant data loss and compliance issues.
  remediation: |
    Configure an activity log alert to fire on "Delete MySQL Database" events with the condition set to "Microsoft.DBforMySQL/servers/databases/delete" and ensure that an action group is attached to manage notifications.
  reference:
    - https://docs.microsoft.com/en-us/azure/azure-monitor/platform/alerts-activity-log
  tags: cloud,devops,azure,microsoft,mysql,azure-cloud-config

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
          - "Microsoft.DBforMySQL/servers/databases/delete"
        negative: true

    extractors:
      - type: dsl
        dsl:
          - 'id + " does not have the correct alert configuration for Delete MySQL Database events"'
# digest: 4a0a0047304502203891a70a07899ac1b60f3f78e68d07e6f8ef8a0220242c448e45b84c8a823aac022100d943c9e0464edb428153c0461b4c101aebd033ada992d887908b2128f0b74649:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-db-mysql-delete-unalerted-azure-mysql-database-delete-alert-not-configured.yaml`](../../pocs/2025/2025_azure-db-mysql-delete-unalerted-azure-mysql-database-delete-alert-not-configured.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/activitylog/azure-db-mysql-delete-unalerted.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/ActivityLog/delete-my-sql-database-alert-in-use.html
- https://www.binadox.com/blog/binadox-article-delete-my-sql-database-alert-in-use/
- https://docs.datadoghq.com/security/default_rules/kl4-bv9-4rt/
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
