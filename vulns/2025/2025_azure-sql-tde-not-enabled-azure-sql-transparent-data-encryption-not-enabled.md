---
title: 'azure-sql-tde-not-enabled: Azure SQL Transparent Data Encryption Not Enabled'
cve: ''
severity: 中危
type: ''
vendor: microsoft
product: Azure SQL
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/sql/azure-sql-tde-not-enabled.yaml
biupoc_url: https://poc.biu.life/ti/vaqcNgu7KCXzPwEyAx13jJYoK6RluAj1QZNo701L3_ka0YngqGe7-jOBbozDMmDrqWyZDySYrNpoOp7xcRA7OgL6WHSYq1zRdVwGQtZXrwp9FUxRspwO1OXs3kGA
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/sql/azure-sql-tde-not-enabled.yaml
- https://learn.microsoft.com/en-us/azure/azure-sql/database/transparent-data-encryption-tde-overview
- https://learn.microsoft.com/en-us/azure/azure-arc/data/configure-transparent-data-encryption-sql-managed-instance
- https://oneuptime.com/blog/post/2026-02-16-how-to-enable-transparent-data-encryption-tde-in-azure-sql-database/view
- https://learn.microsoft.com/en-us/azure/azure-sql/database/transparent-data-encryption-byok-configure
- https://www.azadvertizer.net/azpolicyadvertizer/17k78e20-9358-41c9-923c-fb736d382a12.html
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/Sql/azure-sql-mi-tde-cmk.html
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
---

# azure-sql-tde-not-enabled: Azure SQL Transparent Data Encryption Not Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/vaqcNgu7KCXzPwEyAx13jJYoK6RluAj1QZNo701L3_ka0YngqGe7-jOBbozDMmDrqWyZDySYrNpoOp7xcRA7OgL6WHSYq1zRdVwGQtZXrwp9FUxRspwO1OXs3kGA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Azure SQL
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that Transparent Data Encryption (also known as encryption at rest) is enabled for all SQL databases available within your Microsoft Azure cloud account for protecting your data at rest.

## PoC

```yaml
id: azure-sql-tde-not-enabled
info:
  name: Azure SQL Transparent Data Encryption Not Enabled
  author: princechaddha
  severity: medium
  description: |
    Ensure that Transparent Data Encryption (also known as encryption at rest) is enabled for all SQL databases available within your Microsoft Azure cloud account for protecting your data at rest.
  impact: |
    Disabling TDE can expose sensitive data at rest to potential breaches, failing to comply with best security practices and regulatory requirements.
  remediation: |
    Enable Transparent Data Encryption on all your Azure SQL databases to protect data at rest using encryption.
  reference:
    - https://docs.microsoft.com/en-us/azure/azure-sql/database/transparent-data-encryption-tde-overview
  tags: cloud,devops,azure,microsoft,sql-database,azure-cloud-config

flow: |
  code(1);
  for (let serverId of iterate(template.serverIds)) {
    set("serverId", serverId);
    code(2);
    for (let databaseId of iterate(template.databaseIds)) {
      set("databaseId", databaseId);
      code(3);
    }
  }

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: |
      az sql server list --query '[*].id'

    extractors:
      - type: json
        name: serverIds
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
      az sql db list --ids "$serverId" --query '[*].id'

    extractors:
      - type: json
        name: databaseIds
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
      az sql db tde show --ids "$databaseId" --query 'status'

    matchers:
      - type: word
        words:
          - 'Disabled'

    extractors:
      - type: dsl
        dsl:
          - 'serverId + " database " + databaseId + " has TDE disabled"'
# digest: 4a0a004730450220047db714609f1a7668e36eb833ec8f8f0877d79cc64dacc972c5dc9428615a5c022100d7898b10e00ea726228cf623eeb6779b75786c992e270c7bae793e1524aa1bb0:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-sql-tde-not-enabled-azure-sql-transparent-data-encryption-not-enabled.yaml`](../../pocs/2025/2025_azure-sql-tde-not-enabled-azure-sql-transparent-data-encryption-not-enabled.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/sql/azure-sql-tde-not-enabled.yaml
- https://learn.microsoft.com/en-us/azure/azure-sql/database/transparent-data-encryption-tde-overview
- https://learn.microsoft.com/en-us/azure/azure-arc/data/configure-transparent-data-encryption-sql-managed-instance
- https://oneuptime.com/blog/post/2026-02-16-how-to-enable-transparent-data-encryption-tde-in-azure-sql-database/view
- https://learn.microsoft.com/en-us/azure/azure-sql/database/transparent-data-encryption-byok-configure
- https://www.azadvertizer.net/azpolicyadvertizer/17k78e20-9358-41c9-923c-fb736d382a12.html
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/Sql/azure-sql-mi-tde-cmk.html
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
