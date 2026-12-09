---
title: 'azure-sql-fw-rule-unalerted: Azure SQL Server Firewall Rule Create/Update/Delete Alert Not Configured'
cve: ''
severity: 高危
type: ''
vendor: microsoft
product: Azure SQL Server
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/activitylog/azure-sql-fw-rule-unalerted.yaml
biupoc_url: https://poc.biu.life/ti/DXp4m1hPGobB9ZyVsCMIJXfSPVZgln7_71J0dD8BZN_IZ5vvVcuJa7NFX9FTntEIdObPJbKk1RJ8wvlZ4EAv9qRZeHNGq5oLVVYXNQ6FUvJ-v2EMlwDatK12SFtORVCvzhbaEscamaKbOylZ38AHHTE
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/activitylog/azure-sql-fw-rule-unalerted.yaml
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/ActivityLog/create-or-update-or-delete-sql-server-firewall-rule-alert.html
- https://avd.aquasec.com/misconfig/azure/log-alerts/sql-server-firewall-rule-alerts-monitor/
- https://help.drata.com/en/articles/9828846-test-250-azure-log-alert-for-create-or-update-sql-server-firewall-rule
- https://www.binadox.com/blog/binadox-article-create-or-update-or-delete-sql-server-firewall-rule-alert/
- https://www.tenable.com/audits/items/CIS_Microsoft_Azure_Foundations_L1_v1.3.1.audit:83ccd7608fcc3b9a1b1aa79473d5756a
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
---

# azure-sql-fw-rule-unalerted: Azure SQL Server Firewall Rule Create/Update/Delete Alert Not Configured

> 数据来源：[BiuPoC](https://poc.biu.life/ti/DXp4m1hPGobB9ZyVsCMIJXfSPVZgln7_71J0dD8BZN_IZ5vvVcuJa7NFX9FTntEIdObPJbKk1RJ8wvlZ4EAv9qRZeHNGq5oLVVYXNQ6FUvJ-v2EMlwDatK12SFtORVCvzhbaEscamaKbOylZ38AHHTE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Azure SQL Server
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that an Azure activity log alert is fired whenever “Create”, “Update” or “Delete SQL Server Firewall Rule” events are triggered in your Microsoft Azure cloud account. Activity log alerts get activated when a new activity log event that matches the condition specified in the alert occurs. In this case, the condition required for the alert is 'Whenever the Administrative Activity Log "Create/Update/Delete server firewall rule (Microsoft.Sql/servers/firewallRules)" has "any" level, with "any" status and event is initiated by "any"'.

## PoC

```yaml
id: azure-sql-fw-rule-unalerted
info:
  name: Azure SQL Server Firewall Rule Create/Update/Delete Alert Not Configured
  author: princechaddha
  severity: high
  description: |
    Ensure that an Azure activity log alert is fired whenever “Create”, “Update” or “Delete SQL Server Firewall Rule” events are triggered in your Microsoft Azure cloud account. Activity log alerts get activated when a new activity log event that matches the condition specified in the alert occurs. In this case, the condition required for the alert is 'Whenever the Administrative Activity Log "Create/Update/Delete server firewall rule (Microsoft.Sql/servers/firewallRules)" has "any" level, with "any" status and event is initiated by "any"'.
  impact: |
    Not having alerts for Create, Update, or Delete SQL Server Firewall Rule events can allow unauthorized changes to go unnoticed, leading to potential security vulnerabilities in database access management.
  remediation: |
    Configure activity log alerts to monitor "Create, Update, or Delete SQL Server Firewall Rule" events by setting the alert condition to "Microsoft.Sql/servers/firewallRules/write" and attaching an action group to handle notifications.
  reference:
    - https://docs.microsoft.com/en-us/azure/azure-monitor/platform/alerts-activity-log
  tags: cloud,devops,azure,microsoft,sql-server,azure-cloud-config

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
          - "Microsoft.Sql/servers/firewallRules/write"
        negative: true

    extractors:
      - type: dsl
        dsl:
          - 'id + " does not have the correct alert configuration for Create/Update/Delete SQL Server Firewall Rule events"'
# digest: 4a0a00473045022036e57492028a4d27bddd6dee99a05a807c31c7fd468ac8f3bc4b88156674086b0221009812cbed501f180475f59147ff99aa4eb1e3e06a96d0dd095cab734cecc3c301:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-sql-fw-rule-unalerted-azure-sql-server-firewall-rule-create-update-delete-alert-not.yaml`](../../pocs/2025/2025_azure-sql-fw-rule-unalerted-azure-sql-server-firewall-rule-create-update-delete-alert-not.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/activitylog/azure-sql-fw-rule-unalerted.yaml
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/ActivityLog/create-or-update-or-delete-sql-server-firewall-rule-alert.html
- https://avd.aquasec.com/misconfig/azure/log-alerts/sql-server-firewall-rule-alerts-monitor/
- https://help.drata.com/en/articles/9828846-test-250-azure-log-alert-for-create-or-update-sql-server-firewall-rule
- https://www.binadox.com/blog/binadox-article-create-or-update-or-delete-sql-server-firewall-rule-alert/
- https://www.tenable.com/audits/items/CIS_Microsoft_Azure_Foundations_L1_v1.3.1.audit:83ccd7608fcc3b9a1b1aa79473d5756a
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
