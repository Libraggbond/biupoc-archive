---
title: 'azure-postgresql-db-update-unalerted: Azure PostgreSQL Database Create/Update Alert Not Configured'
cve: ''
severity: 高危
type: ''
vendor: postgresql
product: Azure PostgreSQL
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/activitylog/azure-postgresql-db-update-unalerted.yaml
biupoc_url: https://poc.biu.life/ti/ssIL8DO8cEJaI2_jj-sUjIQYDY6Z7OzSLBJ7IHmw7-4nPV-bufYqHHVSfwmJd4S-42basqfCayK0S_GCidfwpoI4lo4zJBX-ZwsmH-fZF2eyPjiLZLMP66-yYCswQhit1oJHchdRyUT7UWg
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/activitylog/azure-postgresql-db-update-unalerted.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://github.com/projectdiscovery/nuclei-templates/issues/10997
- https://www.binadox.com/blog/binadox-article-create-update-postgre-sql-database-alert-in-use/
---

# azure-postgresql-db-update-unalerted: Azure PostgreSQL Database Create/Update Alert Not Configured

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ssIL8DO8cEJaI2_jj-sUjIQYDY6Z7OzSLBJ7IHmw7-4nPV-bufYqHHVSfwmJd4S-42basqfCayK0S_GCidfwpoI4lo4zJBX-ZwsmH-fZF2eyPjiLZLMP66-yYCswQhit1oJHchdRyUT7UWg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Azure PostgreSQL
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that an Azure activity log alert is fired whenever “Create/Update PostgreSQL Database” events are triggered within your Microsoft Azure cloud account. The log alerts get triggered when a new activity log event that matches the condition specified in the alert configuration occurs. For this conformity rule, the matched condition is "Whenever the Activity Log has an event with Category='Administrative', Signal name='Create/Update PostgreSQL Database (servers/databases)'"

## PoC

```yaml
id: azure-postgresql-db-update-unalerted
info:
  name: Azure PostgreSQL Database Create/Update Alert Not Configured
  author: princechaddha
  severity: high
  description: |
    Ensure that an Azure activity log alert is fired whenever “Create/Update PostgreSQL Database” events are triggered within your Microsoft Azure cloud account. The log alerts get triggered when a new activity log event that matches the condition specified in the alert configuration occurs. For this conformity rule, the matched condition is "Whenever the Activity Log has an event with Category='Administrative', Signal name='Create/Update PostgreSQL Database (servers/databases)'"
  impact: |
    Without proper alert rules configured for monitoring "Create or Update PostgreSQL Database" events, unauthorized or unwanted changes might go unnoticed, leading to potential security risks.
  remediation: |
    Ensure alert rules are properly configured to monitor and notify on "Create or Update PostgreSQL Database" events by setting the alert condition to "Microsoft.DBforPostgreSQL/servers/databases/write" and ensuring that an action group is attached to manage notifications.
  reference:
    - https://docs.microsoft.com/en-us/azure/azure-monitor/platform/alerts-activity-log
  tags: cloud,devops,azure,microsoft,postgresql,azure-cloud-config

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
          - "Microsoft.DBforPostgreSQL/servers/databases/write"
        negative: true

    extractors:
      - type: dsl
        dsl:
          - 'id + " does not have the correct alert configuration for Create/Update PostgreSQL Database events"'
# digest: 4b0a00483046022100c6cbb098f7e45b09a7699980f3be1095996805532ea482cd4cd92efa81ee993d022100f1fe6f4623a8ff48c92dad51be8f085bacae595a4eee7b6234737e38fa8c1c7e:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-postgresql-db-update-unalerted-azure-postgresql-database-create-update-alert-not-con.yaml`](../../pocs/2025/2025_azure-postgresql-db-update-unalerted-azure-postgresql-database-create-update-alert-not-con.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/activitylog/azure-postgresql-db-update-unalerted.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://github.com/projectdiscovery/nuclei-templates/issues/10997
- https://www.binadox.com/blog/binadox-article-create-update-postgre-sql-database-alert-in-use/
