---
title: 'azure-mysql-db-update-unalerted: Azure MySQL Database Create/Update Alert Not Configured'
cve: ''
severity: 高危
type: ''
vendor: microsoft
product: Azure MySQL Database
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/activitylog/azure-mysql-db-update-unalerted.yaml
biupoc_url: https://poc.biu.life/ti/BZIK5sJIpKytq_AjtMYb-0CPPu8IxRgUv3QRC-nf2BnzplkX_Lsy9osk2kB5UW-KuZLtQ8vqSXESD_Rrh0LR6hhBsGr9gmqAnALojzYl5XBjhZVIFoLda_jxyp_BPKIaLtpZiR9JxQ
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/activitylog/azure-mysql-db-update-unalerted.yaml
- https://github.com/projectdiscovery/nuclei-templates/releases/tag/v10.0.0
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://docs.datadoghq.com/security/default_rules/20s-ggd-85j/
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/ActivityLog/create-update-sql-database-alert-in-use.html
---

# azure-mysql-db-update-unalerted: Azure MySQL Database Create/Update Alert Not Configured

> 数据来源：[BiuPoC](https://poc.biu.life/ti/BZIK5sJIpKytq_AjtMYb-0CPPu8IxRgUv3QRC-nf2BnzplkX_Lsy9osk2kB5UW-KuZLtQ8vqSXESD_Rrh0LR6hhBsGr9gmqAnALojzYl5XBjhZVIFoLda_jxyp_BPKIaLtpZiR9JxQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Azure MySQL Database
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that an Azure activity log alert is fired whenever "Create/Update MySQL Database" events are triggered within your Microsoft Azure cloud account. The log alerts get triggered when a new activity log event that matches the condition specified in the alert configuration occurs. For this conformity rule, the matched condition is "Whenever the Activity Log has an event with Category='Administrative', Signal name='Create/Update MySQL Database (servers/databases)'".

## PoC

```yaml
id: azure-mysql-db-update-unalerted
info:
  name: Azure MySQL Database Create/Update Alert Not Configured
  author: princechaddha
  severity: high
  description: |
    Ensure that an Azure activity log alert is fired whenever "Create/Update MySQL Database" events are triggered within your Microsoft Azure cloud account. The log alerts get triggered when a new activity log event that matches the condition specified in the alert configuration occurs. For this conformity rule, the matched condition is "Whenever the Activity Log has an event with Category='Administrative', Signal name='Create/Update MySQL Database (servers/databases)'".
  impact: |
    Without proper alert rules configured for monitoring "Create or Update MySQL Database" events, unauthorized or unwanted changes might go unnoticed, leading to potential security risks.
  remediation: |
    Ensure alert rules are properly configured to monitor and notify on "Create or Update MySQL Database" events by setting the alert condition to "Microsoft.DBforMySQL/servers/databases/write" and ensuring that an action group is attached to manage notifications.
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
          - "Microsoft.DBforMySQL/servers/databases/write"
        negative: true

    extractors:
      - type: dsl
        dsl:
          - 'id + " does not have the correct alert configuration for Create/Update MySQL Database events"'
# digest: 490a0046304402206e05d40c4618619e7345c4628451fce580df6df024887036e43808f5035a2b2002205b6693d8b3a9ec262786adf8677823b4bec2bb664313b11f5522a00fd5af8be1:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-mysql-db-update-unalerted-azure-mysql-database-create-update-alert-not-configured.yaml`](../../pocs/2025/2025_azure-mysql-db-update-unalerted-azure-mysql-database-create-update-alert-not-configured.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/activitylog/azure-mysql-db-update-unalerted.yaml
- https://github.com/projectdiscovery/nuclei-templates/releases/tag/v10.0.0
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://docs.datadoghq.com/security/default_rules/20s-ggd-85j/
- https://www.trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/ActivityLog/create-update-sql-database-alert-in-use.html
