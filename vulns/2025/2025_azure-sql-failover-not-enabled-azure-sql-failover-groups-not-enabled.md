---
title: 'azure-sql-failover-not-enabled: Azure SQL Failover Groups Not Enabled'
cve: ''
severity: 中危
type: ''
vendor: microsoft
product: azure sql failover not enabled
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/sql/azure-sql-failover-not-enabled.yaml
biupoc_url: https://poc.biu.life/ti/KIGdygBjR7Q11oU9EIKiRsCesSDi1BTebpzWRCpdFKwNYRCKyzUBnNB2OLuv79-tLqscxuZIjW2f487hQtjhaDqXRHN255O2J0md8zoEa3h9
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/sql/azure-sql-failover-not-enabled.yaml
- https://learn.microsoft.com/en-us/azure/azure-sql/database/failover-group-configure-sql-db
- https://learn.microsoft.com/en-us/azure/azure-sql/database/failover-group-sql-db
- https://cloud-kb.sentinelone.com/auto-failover-groups-disabled
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/Sql/enable-auto-failover-groups.html
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://learn.microsoft.com/en-us/azure/azure-sql/managed-instance/failover-group-configure-sql-mi
---

# azure-sql-failover-not-enabled: Azure SQL Failover Groups Not Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/KIGdygBjR7Q11oU9EIKiRsCesSDi1BTebpzWRCpdFKwNYRCKyzUBnNB2OLuv79-tLqscxuZIjW2f487hQtjhaDqXRHN255O2J0md8zoEa3h9) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：azure sql failover not enabled
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that Microsoft Azure SQL database servers are using auto-failover groups in order to enable database replication and automatic failover. A Microsoft Azure SQL failover group is designed to automatically manage replication, connectivity, high availability, and failover for a set of SQL databases.

## PoC

```yaml
id: azure-sql-failover-not-enabled
info:
  name: Azure SQL Failover Groups Not Enabled
  author: princechaddha
  severity: medium
  description: |
    Ensure that Microsoft Azure SQL database servers are using auto-failover groups in order to enable database replication and automatic failover. A Microsoft Azure SQL failover group is designed to automatically manage replication, connectivity, high availability, and failover for a set of SQL databases.
  impact: |
    Not using auto-failover groups may lead to higher risks of downtime and data loss due to the lack of automatic failover capabilities.
  remediation: |
    Enable auto-failover groups on your Azure SQL database servers to ensure high availability and automatic failover capabilities are in place.
  reference:
    - https://docs.microsoft.com/en-us/azure/azure-sql/database/auto-failover-group-overview
  tags: cloud,devops,azure,microsoft,azure-sql,azure-cloud-config

flow: |
  code(1);
  for (let ServerData of iterate(template.serverList)) {
    ServerData = JSON.parse(ServerData);
    set("id", ServerData.id);
    code(2);
    }

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: |
      az sql server list --query '[*].{"id":id}'

    extractors:
      - type: json
        name: serverList
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
      az sql failover-group list --ids "$id" --output json

    matchers-condition: and
    matchers:
      - type: word
        words:
          - '[]'

    extractors:
      - type: dsl
        dsl:
          - 'id + " does not have auto-failover enabled."'
# digest: 4b0a004830460221009677224c2225f16a342af51179a0a16a6f6a624747983c8907c2b5a168f69e980221008b50f5e76b382facdfbe81f5debb24e6af1440022670b0ef87da37edb399283d:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-sql-failover-not-enabled-azure-sql-failover-groups-not-enabled.yaml`](../../pocs/2025/2025_azure-sql-failover-not-enabled-azure-sql-failover-groups-not-enabled.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/sql/azure-sql-failover-not-enabled.yaml
- https://learn.microsoft.com/en-us/azure/azure-sql/database/failover-group-configure-sql-db
- https://learn.microsoft.com/en-us/azure/azure-sql/database/failover-group-sql-db
- https://cloud-kb.sentinelone.com/auto-failover-groups-disabled
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/Sql/enable-auto-failover-groups.html
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://learn.microsoft.com/en-us/azure/azure-sql/managed-instance/failover-group-configure-sql-mi
