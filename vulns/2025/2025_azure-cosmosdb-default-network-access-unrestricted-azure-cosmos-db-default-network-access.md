---
title: 'azure-cosmosdb-default-network-access-unrestricted: Azure Cosmos DB Default Network Access Unrestricted'
cve: ''
severity: 中危
type: ''
vendor: microsoft
product: Azure Cosmos DB
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/cosmosdb/azure-cosmosdb-default-network-access-unrestricted.yaml
biupoc_url: https://poc.biu.life/ti/7r9owUjBT_It7TB2BogKl71HS5I6mxVnhrBFGIrcPIRgqrpDebef5zA53Sz_NlzYxayPfGDyy9ZYv6tfFcvaicsfv04W16EnRGOLeqIvPA3zVn17MhYgtkYeM7v48JFy9aWdQMjn
references:
- https://orca.security/resources/blog/cosmos-db-accounts-unrestricted-network-access/
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/CosmosDB/restrict-default-network-access.html
- https://cloudanix.com/docs/azure/audit/azuresqlaudit/rules/azure_audit_cosmosdb_restrict_default_network_access
- https://learn.microsoft.com/en-us/azure/cosmos-db/policy-reference
- https://www.azadvertizer.net/azpolicyadvertizer/797b37f7-06b8-444c-b1ad-fc62867f335a.html
- https://www.azadvertizer.net/azpolicyadvertizer/862e97cf-49fc-4a5c-9de4-40d4e2e7c8eb.html
- https://learn.microsoft.com/en-us/azure/cosmos-db/how-to-configure-vnet-service-endpoint
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
---

# azure-cosmosdb-default-network-access-unrestricted: Azure Cosmos DB Default Network Access Unrestricted

> 数据来源：[BiuPoC](https://poc.biu.life/ti/7r9owUjBT_It7TB2BogKl71HS5I6mxVnhrBFGIrcPIRgqrpDebef5zA53Sz_NlzYxayPfGDyy9ZYv6tfFcvaicsfv04W16EnRGOLeqIvPA3zVn17MhYgtkYeM7v48JFy9aWdQMjn) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Azure Cosmos DB
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that your Azure Cosmos DB accounts are configured to deny access to traffic from all networks, including the public Internet. By restricting the public access to your Azure Cosmos DB accounts, you add an additional layer of security to the account resources, as the default action is to accept requests from any source. To limit access to trusted networks and/or IP addresses only, you must update the firewall and the virtual network configuration for your Cosmos DB accounts.

## PoC

```yaml
id: azure-cosmosdb-default-network-access-unrestricted
info:
  name: Azure Cosmos DB Default Network Access Unrestricted
  author: princechaddha
  severity: medium
  description: |
    Ensure that your Azure Cosmos DB accounts are configured to deny access to traffic from all networks, including the public Internet. By restricting the public access to your Azure Cosmos DB accounts, you add an additional layer of security to the account resources, as the default action is to accept requests from any source. To limit access to trusted networks and/or IP addresses only, you must update the firewall and the virtual network configuration for your Cosmos DB accounts.
  impact: |
    Not restricting default network access can expose Azure Cosmos DB accounts to potential unauthorized access and security vulnerabilities from the public Internet.
  remediation: |
    Update the firewall settings and enable Virtual Network filtering on your Azure Cosmos DB accounts to restrict access to trusted networks and IP addresses only.
  reference:
    - https://docs.microsoft.com/en-us/azure/cosmos-db/how-to-configure-firewall-vnet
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
      az cosmosdb show --ids $id --query "{publicNetworkAccess: publicNetworkAccess, virtualNetworkRules: virtualNetworkRules}" --output json

    matchers:
      - type: word
        words:
          - '"publicNetworkAccess": "Enabled"'

    extractors:
      - type: dsl
        dsl:
          - 'id + " is unrestricted with default network access"'
# digest: 490a0046304402201b52806f47e1c0a2e8267269a5aef2f8cd84daf085c320160c0a22c9a32f16b902204f6da44a563362ae4fc20de0be0cbbe1e4412896d6149e06a8aa4a3928ad124c:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-cosmosdb-default-network-access-unrestricted-azure-cosmos-db-default-network-access.yaml`](../../pocs/2025/2025_azure-cosmosdb-default-network-access-unrestricted-azure-cosmos-db-default-network-access.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/cosmosdb/azure-cosmosdb-default-network-access-unrestricted.yaml
- https://orca.security/resources/blog/cosmos-db-accounts-unrestricted-network-access/
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/CosmosDB/restrict-default-network-access.html
- https://cloudanix.com/docs/azure/audit/azuresqlaudit/rules/azure_audit_cosmosdb_restrict_default_network_access
- https://learn.microsoft.com/en-us/azure/cosmos-db/policy-reference
- https://www.azadvertizer.net/azpolicyadvertizer/797b37f7-06b8-444c-b1ad-fc62867f335a.html
- https://www.azadvertizer.net/azpolicyadvertizer/862e97cf-49fc-4a5c-9de4-40d4e2e7c8eb.html
- https://learn.microsoft.com/en-us/azure/cosmos-db/how-to-configure-vnet-service-endpoint
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
