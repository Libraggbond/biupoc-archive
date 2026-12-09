---
title: 'azure-synapse-sqlpool-tde-disabled: Azure Synapse Analytics SQL Pool Transparent Data Encryption Not Enabled'
cve: ''
severity: 高危
type: ''
vendor: microsoft
product: Azure Synapse SQL Pool
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/synapse/azure-synapse-sqlpool-tde-disabled.yaml
biupoc_url: https://poc.biu.life/ti/PfnNDiYBHkfSZIxNUXz7w3ovMbo0F0RuC7-9RJFGnSRHKcKcIJWs7ArUZT4EvEfz9Qeh4lTqN4ZYiqF1c0bOiD_NFlcuD6jDiBWfj8L-RWa6JYEiinnfdC84_VDnYj66dHl7o7AiHaZUaJ15w3NA0x4lJlk
references:
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/Synapse/azure-synapse-tde-sql-pool.html
- https://learn.microsoft.com/en-us/azure/synapse-analytics/sql-data-warehouse/sql-data-warehouse-encryption-tde
- https://learn.microsoft.com/en-us/azure/synapse-analytics/sql-data-warehouse/sql-data-warehouse-encryption-tde-tsql
- https://github.com/hashicorp/terraform-provider-azurerm/issues/14000
- https://learn.microsoft.com/en-us/answers/questions/669616/azure-synapse-sql-pool-with-tde-deployment-fails
- https://www.azadvertizer.net/azpolicyadvertizer/cfaf0007-99c7-4b01-b36b-4048872ac978.html
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/azure-policies/azure-general-policies/bc-azure-241
- https://learn.microsoft.com/en-us/cli/azure/synapse/sql/pool/tde?view=azure-cli-latest
- https://docs.trendmicro.com/en-us/documentation/article/trend-micro-cloud-one-main-enable-transparent-data-encryption
---

# azure-synapse-sqlpool-tde-disabled: Azure Synapse Analytics SQL Pool Transparent Data Encryption Not Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/PfnNDiYBHkfSZIxNUXz7w3ovMbo0F0RuC7-9RJFGnSRHKcKcIJWs7ArUZT4EvEfz9Qeh4lTqN4ZYiqF1c0bOiD_NFlcuD6jDiBWfj8L-RWa6JYEiinnfdC84_VDnYj66dHl7o7AiHaZUaJ15w3NA0x4lJlk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Azure Synapse SQL Pool
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that Transparent Data Encryption (TDE) is enabled for all dedicated SQL pools within Microsoft Azure Synapse Analytics workspaces in order to protect your data at rest and help meet compliance requirements.

## PoC

```yaml
id: azure-synapse-sqlpool-tde-disabled
info:
  name: Azure Synapse Analytics SQL Pool Transparent Data Encryption Not Enabled
  author: princechaddha
  severity: high
  description: |
    Ensure that Transparent Data Encryption (TDE) is enabled for all dedicated SQL pools within Microsoft Azure Synapse Analytics workspaces in order to protect your data at rest and help meet compliance requirements.
  impact: |
    Failing to enable Transparent Data Encryption (TDE) can result in non-compliance with regulatory requirements and increased risk of unauthorized access to sensitive data at rest.
  remediation: |
    Enable Transparent Data Encryption (TDE) for all Azure Synapse Analytics dedicated SQL pools to ensure your data at rest is encrypted and secure.
  reference:
    - https://docs.microsoft.com/en-us/azure/synapse-analytics/sql-data-warehouse/sql-data-warehouse-overview-what-is
  tags: cloud,devops,azure,microsoft,synapse,azure-cloud-config

flow: |
  code(1);
  for (let workspaceId of iterate(template.workspaceIds)) {
    set("workspaceId", workspaceId);
    code(2);
    for (let sqlPoolId of iterate(template.sqlPoolIds)) {
      set("sqlPoolId", sqlPoolId);
      code(3);
    }
  }

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: |
      az synapse workspace list --query '[*].id'

    extractors:
      - type: json
        name: workspaceIds
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
      az synapse sql pool list --workspace-name "$workspaceId" --resource-group "$resourceGroup" --query '[*].id'

    extractors:
      - type: json
        name: sqlPoolIds
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
      az synapse sql pool tde show --ids "$sqlPoolId" --transparent-data-encryption-name current --query 'status'

    matchers:
      - type: word
        words:
          - '"Disabled"'

    extractors:
      - type: dsl
        dsl:
          - 'workspaceId + " " + sqlPoolId + " does not have TDE enabled"'
# digest: 4b0a00483046022100d1bf8c0b94ccc83007bdf0bc346ec0c2b78e34e7ab1246ee4a1b3545faba924d022100a86dc75b0764b050974230a9391e772463a3c0ae6767d3a6e45f6bb66ae90b3b:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-synapse-sqlpool-tde-disabled-azure-synapse-analytics-sql-pool-transparent-data-encry.yaml`](../../pocs/2025/2025_azure-synapse-sqlpool-tde-disabled-azure-synapse-analytics-sql-pool-transparent-data-encry.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/synapse/azure-synapse-sqlpool-tde-disabled.yaml
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/Synapse/azure-synapse-tde-sql-pool.html
- https://learn.microsoft.com/en-us/azure/synapse-analytics/sql-data-warehouse/sql-data-warehouse-encryption-tde
- https://learn.microsoft.com/en-us/azure/synapse-analytics/sql-data-warehouse/sql-data-warehouse-encryption-tde-tsql
- https://github.com/hashicorp/terraform-provider-azurerm/issues/14000
- https://learn.microsoft.com/en-us/answers/questions/669616/azure-synapse-sql-pool-with-tde-deployment-fails
- https://www.azadvertizer.net/azpolicyadvertizer/cfaf0007-99c7-4b01-b36b-4048872ac978.html
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/azure-policies/azure-general-policies/bc-azure-241
- https://learn.microsoft.com/en-us/cli/azure/synapse/sql/pool/tde?view=azure-cli-latest
- https://docs.trendmicro.com/en-us/documentation/article/trend-micro-cloud-one-main-enable-transparent-data-encryption
