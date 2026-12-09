---
title: 'azure-postgresql-db-delete-unalerted: Azure PostgreSQL Database Delete Alert Not Configured'
cve: ''
severity: 高危
type: ''
vendor: postgresql
product: Azure PostgreSQL Database
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/activitylog/azure-postgresql-db-delete-unalerted.yaml
biupoc_url: https://poc.biu.life/ti/IXdLkQ8IYbxRsEiNb90oUN2UZxdwBugNai47jZFpbngDeNAdrE_S1CicT6i9uPkFPOHByTV2G7alLHNprcUMgsxXPvzSNZj6v1RmwLw1_9lDQoxiJ-bhhshe1WD-ZBX25amWQNY0
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/activitylog/azure-postgresql-db-delete-unalerted.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://github.com/projectdiscovery/nuclei-templates/issues/10997
- https://docs.datadoghq.com/security/default_rules/kl0-mc2-4gv/
---

# azure-postgresql-db-delete-unalerted: Azure PostgreSQL Database Delete Alert Not Configured

> 数据来源：[BiuPoC](https://poc.biu.life/ti/IXdLkQ8IYbxRsEiNb90oUN2UZxdwBugNai47jZFpbngDeNAdrE_S1CicT6i9uPkFPOHByTV2G7alLHNprcUMgsxXPvzSNZj6v1RmwLw1_9lDQoxiJ-bhhshe1WD-ZBX25amWQNY0) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Azure PostgreSQL Database
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that a Microsoft Azure activity log alert is fired whenever a “Delete PostgreSQL Database” event is triggered within your cloud account. An Azure activity log alert fires each time the action event that matches the condition specified in the alert configuration is triggered. The alert condition that this conformity rule checks for is "Whenever the Activity Log has an event with Category='Administrative', Signal name='Delete PostgreSQL Database (Microsoft.DBforPostgreSQL/servers/databases)'".

## PoC

```yaml
id: azure-postgresql-db-delete-unalerted
info:
  name: Azure PostgreSQL Database Delete Alert Not Configured
  author: princechaddha
  severity: high
  description: |
    Ensure that a Microsoft Azure activity log alert is fired whenever a “Delete PostgreSQL Database” event is triggered within your cloud account. An Azure activity log alert fires each time the action event that matches the condition specified in the alert configuration is triggered. The alert condition that this conformity rule checks for is "Whenever the Activity Log has an event with Category='Administrative', Signal name='Delete PostgreSQL Database (Microsoft.DBforPostgreSQL/servers/databases)'".
  impact: |
    Lack of alerting for "Delete PostgreSQL Database" events can allow unauthorized or accidental deletions to occur without detection, posing a significant risk to data integrity and availability.
  remediation: |
    Configure alert rules to fire when events with the operation name "Microsoft.DBforPostgreSQL/servers/databases/delete" occur, ensuring these critical events are monitored effectively.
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
          - "Microsoft.DBforPostgreSQL/servers/databases/delete"
        negative: true

    extractors:
      - type: dsl
        dsl:
          - 'id + " does not have the correct alert configuration for Delete PostgreSQL Database events"'
# digest: 490a004630440220791db0b169ceb46728d4e63b79fc654d21c8a9d2493779da69ff6fbacfe4c98f02202e1b82a0313b8c74ce96c4ed48ae170f6f3899b96688fd3b5c00e7c1555f0fd3:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-postgresql-db-delete-unalerted-azure-postgresql-database-delete-alert-not-configured.yaml`](../../pocs/2025/2025_azure-postgresql-db-delete-unalerted-azure-postgresql-database-delete-alert-not-configured.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/activitylog/azure-postgresql-db-delete-unalerted.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://github.com/projectdiscovery/nuclei-templates/issues/10997
- https://docs.datadoghq.com/security/default_rules/kl0-mc2-4gv/
