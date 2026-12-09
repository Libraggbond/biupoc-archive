---
title: 'azure-nsg-postgresql-unrestricted: Unrestricted PostgreSQL Database Access in Azure NSGs'
cve: ''
severity: 高危
type: ''
vendor: postgresql
product: Azure NSG PostgreSQL
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/network/azure-nsg-postgresql-unrestricted.yaml
biupoc_url: https://poc.biu.life/ti/9vTYIbXs58PEhr24r38xMLbqvY7GmyF29XKbC7f0KVc2aL6aH2MgMHTnZVz7l0n27JcNlinWs2l9bFJnvf1i1T7vezdsyfEfVywrMxFRLfShkGL1TD2lHbDo0m0a7oo
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/network/azure-nsg-postgresql-unrestricted.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/Network/unrestricted-postgre-sql-access.html
- https://www.binadox.com/blog/binadox-article-unrestricted-postgre-sql-access/
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
---

# azure-nsg-postgresql-unrestricted: Unrestricted PostgreSQL Database Access in Azure NSGs

> 数据来源：[BiuPoC](https://poc.biu.life/ti/9vTYIbXs58PEhr24r38xMLbqvY7GmyF29XKbC7f0KVc2aL6aH2MgMHTnZVz7l0n27JcNlinWs2l9bFJnvf1i1T7vezdsyfEfVywrMxFRLfShkGL1TD2lHbDo0m0a7oo) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Azure NSG PostgreSQL
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that Microsoft Azure network security groups (NSGs) do not allow unrestricted inbound access on TCP port 5432, used by PostgreSQL Database Server, to prevent unauthorized database access.

## PoC

```yaml
id: azure-nsg-postgresql-unrestricted
info:
  name: Unrestricted PostgreSQL Database Access in Azure NSGs
  author: princechaddha
  severity: high
  description: |
    Ensure that Microsoft Azure network security groups (NSGs) do not allow unrestricted inbound access on TCP port 5432, used by PostgreSQL Database Server, to prevent unauthorized database access.
  impact: |
    Unrestricted access on TCP port 5432 can lead to potential data breaches and unauthorized data manipulation by external parties.
  remediation: |
    Implement strict NSG rules to restrict access on TCP port 5432 to only trusted IPs. Consider using additional layers of security, such as VPNs or Azure Private Link, to enhance database security.
  reference:
    - https://docs.microsoft.com/en-us/azure/virtual-network/network-security-groups-overview
  tags: cloud,devops,azure,microsoft,nsg,azure-cloud-config

flow: |
  code(1);
  for (let NsgData of iterate(template.nsgdata)) {
    NsgData = JSON.parse(NsgData)
    set("nsg", NsgData.name)
    set("resourcegroup", NsgData.resourceGroup)
    code(2)
  }

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: |
      az network nsg list --query '[*].{name:name, resourceGroup:resourceGroup}' --output json

    extractors:
      - type: json
        name: nsgdata
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
      az network nsg rule list --nsg-name $nsg --resource-group $resourcegroup --query "[?direction=='Inbound' && access=='Allow' && protocol=='TCP' && (destinationPortRange=='5432')]"

    matchers:
      - type: word
        words:
          - '"sourceAddressPrefix": "*"'
          - '"sourceAddressPrefix": "internet"'
          - '"sourceAddressPrefix": "any"'

    extractors:
      - type: dsl
        dsl:
          - 'nsg + " has unrestricted access on TCP port 5432"'
# digest: 490a0046304402201b091e3162c9ac1108c02e6e940aed4de5ab5fb6449bbadf3ee92df30857b74b02205e224c08a645eefa750325879d69f6b636af8d57d254ff9128105f0126f1b6dc:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-nsg-postgresql-unrestricted-unrestricted-postgresql-database-access-in-azure-nsgs.yaml`](../../pocs/2025/2025_azure-nsg-postgresql-unrestricted-unrestricted-postgresql-database-access-in-azure-nsgs.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/network/azure-nsg-postgresql-unrestricted.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/Network/unrestricted-postgre-sql-access.html
- https://www.binadox.com/blog/binadox-article-unrestricted-postgre-sql-access/
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
