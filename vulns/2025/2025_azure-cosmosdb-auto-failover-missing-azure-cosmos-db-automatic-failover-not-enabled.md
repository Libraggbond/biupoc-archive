---
title: 'azure-cosmosdb-auto-failover-missing: Azure Cosmos DB Automatic Failover Not Enabled'
cve: ''
severity: 高危
type: ''
vendor: microsoft
product: Azure Cosmos DB
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/cosmosdb/azure-cosmosdb-auto-failover-missing.yaml
biupoc_url: https://poc.biu.life/ti/f_K-rFcTQ_2mkFp_8PsbxX_b2fh8jSNAYKU8BSiqxhV207aDayC20Ur-xxZUIvkTeVDV2OErwiptkKhxSOnWmoRdYNXNv9Lcn3vN9dC4C5sQ2PqOo6Iw6rLeNZW0eig0_w
references:
- https://orca.security/resources/blog/cosmos-db-automatic-failover-feature-is-disabled/
- https://learn.microsoft.com/en-us/azure/cosmos-db/disaster-recovery-guidance
- https://learn.microsoft.com/en-us/azure/reliability/reliability-cosmos-db
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/CosmosDB/enable-automatic-failover.html
- https://www.binadox.com/blog/binadox-article-enable-automatic-failover/
- https://learn.microsoft.com/en-us/azure/cosmos-db/how-to-manage-database-account
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://devblogs.microsoft.com/cosmosdb/azure-cosmosdb-per-partition-automatic-failover-preview-annoucment/
- https://learn.microsoft.com/en-us/azure/cosmos-db/how-to-configure-per-partition-automatic-failover
---

# azure-cosmosdb-auto-failover-missing: Azure Cosmos DB Automatic Failover Not Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/f_K-rFcTQ_2mkFp_8PsbxX_b2fh8jSNAYKU8BSiqxhV207aDayC20Ur-xxZUIvkTeVDV2OErwiptkKhxSOnWmoRdYNXNv9Lcn3vN9dC4C5sQ2PqOo6Iw6rLeNZW0eig0_w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Azure Cosmos DB
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that your Microsoft Azure Cosmos DB accounts are using the Automatic Failover feature in order to enable resource replication and fault tolerance at the account level. Automatic failover allows Azure Cosmos DB to failover to the Azure cloud region with the highest failover priority when the source region becomes unavailable, without any additional action from the application or the user. The Cosmos DB account must have two or more regions configured in order to enable the feature.

## PoC

```yaml
id: azure-cosmosdb-auto-failover-missing
info:
  name: Azure Cosmos DB Automatic Failover Not Enabled
  author: princechaddha
  severity: high
  description: |
    Ensure that your Microsoft Azure Cosmos DB accounts are using the Automatic Failover feature in order to enable resource replication and fault tolerance at the account level. Automatic failover allows Azure Cosmos DB to failover to the Azure cloud region with the highest failover priority when the source region becomes unavailable, without any additional action from the application or the user. The Cosmos DB account must have two or more regions configured in order to enable the feature.
  impact: |
    Not enabling Automatic Failover for Cosmos DB accounts may lead to increased downtime and data availability issues during regional outages.
  remediation: |
    Enable the Automatic Failover feature on your Azure Cosmos DB accounts to ensure high availability and fault tolerance across multiple regions.
  reference:
    - https://docs.microsoft.com/en-us/azure/cosmos-db/high-availability
  tags: cloud,devops,azure,microsoft,cosmosdb,azure-cloud-config

flow: |
  code(1);
  for (let CosmosDBData of iterate(template.cosmosDBAccounts)) {
    set("id", CosmosDBData);
    code(2);
  }

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: |
      az cosmosdb list --query '[*].id' --output json

    extractors:
      - type: json
        name: cosmosDBAccounts
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
      az cosmosdb show --ids $id --query 'enableAutomaticFailover' --output json

    matchers:
      - type: word
        words:
          - "false"

    extractors:
      - type: dsl
        dsl:
          - 'id + " does not have Automatic Failover enabled"'
# digest: 4a0a00473045022100e063cdc5b444c7419b7e51a3a4597280b967a79dde875de40474a8cbf9c1c05c022034d80de28225750fca8b8dd8b7b9e6a0a588772ee34f5276bec63979103d9b77:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-cosmosdb-auto-failover-missing-azure-cosmos-db-automatic-failover-not-enabled.yaml`](../../pocs/2025/2025_azure-cosmosdb-auto-failover-missing-azure-cosmos-db-automatic-failover-not-enabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/cosmosdb/azure-cosmosdb-auto-failover-missing.yaml
- https://orca.security/resources/blog/cosmos-db-automatic-failover-feature-is-disabled/
- https://learn.microsoft.com/en-us/azure/cosmos-db/disaster-recovery-guidance
- https://learn.microsoft.com/en-us/azure/reliability/reliability-cosmos-db
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/CosmosDB/enable-automatic-failover.html
- https://www.binadox.com/blog/binadox-article-enable-automatic-failover/
- https://learn.microsoft.com/en-us/azure/cosmos-db/how-to-manage-database-account
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://devblogs.microsoft.com/cosmosdb/azure-cosmosdb-per-partition-automatic-failover-preview-annoucment/
- https://learn.microsoft.com/en-us/azure/cosmos-db/how-to-configure-per-partition-automatic-failover
