---
title: 'azure-nsg-oracle-db-unrestricted: Unrestricted Oracle Database Access in Azure NSGs'
cve: ''
severity: 高危
type: ''
vendor: oracle
product: oracle database
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/network/azure-nsg-oracle-db-unrestricted.yaml
biupoc_url: https://poc.biu.life/ti/S5t2XybO-swyY5n6v1twPjtVWCcw3O1wp_m5mr3gSvW7QOZRCnCaNKfSht3t4iUD3ay-y2nkzjjkQKVRYU8DxatfspXbEfEMBwKw5yn1UytdRvq6t8aJecpyTZP-
references:
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/Network/unrestricted-oracle-access.html
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://learn.microsoft.com/en-us/azure/cloud-adoption-framework/scenarios/oracle-on-azure/oracle-security-overview-odaa
- https://learn.microsoft.com/en-us/azure/oracle/oracle-db/oracle-database-network-plan
- https://docs.oracle.com/en-us/iaas/Content/database-at-azure/overview.htm
---

# azure-nsg-oracle-db-unrestricted: Unrestricted Oracle Database Access in Azure NSGs

> 数据来源：[BiuPoC](https://poc.biu.life/ti/S5t2XybO-swyY5n6v1twPjtVWCcw3O1wp_m5mr3gSvW7QOZRCnCaNKfSht3t4iUD3ay-y2nkzjjkQKVRYU8DxatfspXbEfEMBwKw5yn1UytdRvq6t8aJecpyTZP-) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：oracle database
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that Microsoft Azure network security groups (NSGs) do not allow unrestricted inbound access on TCP port 1521, used for Oracle Database, to protect against unauthorized database access.

## PoC

```yaml
id: azure-nsg-oracle-db-unrestricted
info:
  name: Unrestricted Oracle Database Access in Azure NSGs
  author: princechaddha
  severity: high
  description: |
    Ensure that Microsoft Azure network security groups (NSGs) do not allow unrestricted inbound access on TCP port 1521, used for Oracle Database, to protect against unauthorized database access.
  impact: |
    Unrestricted access on TCP port 1521 can expose Oracle databases to potential cyber-attacks, leading to data breaches or loss.
  remediation: |
    Modify NSG rules to restrict access on TCP port 1521. Implement strict access controls and monitor connections to ensure only authorized access.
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
      az network nsg rule list --nsg-name $nsg --resource-group $resourcegroup --query "[?direction=='Inbound' && access=='Allow' && protocol=='TCP' && (destinationPortRange=='1521')]"

    matchers:
      - type: word
        words:
          - '"sourceAddressPrefix": "*"'
          - '"sourceAddressPrefix": "internet"'
          - '"sourceAddressPrefix": "any"'

    extractors:
      - type: dsl
        dsl:
          - 'nsg + " has unrestricted access on TCP port 1521"'
# digest: 490a004630440220592326102ef1481ce348fab6a908adce4d462338a37fd12f1e1064b987e4e3490220454550f326f325c90833157b258dc837c93a6d9d4322e07fe1e77591ccdf8703:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-nsg-oracle-db-unrestricted-unrestricted-oracle-database-access-in-azure-nsgs.yaml`](../../pocs/2025/2025_azure-nsg-oracle-db-unrestricted-unrestricted-oracle-database-access-in-azure-nsgs.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/network/azure-nsg-oracle-db-unrestricted.yaml
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/Network/unrestricted-oracle-access.html
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://learn.microsoft.com/en-us/azure/cloud-adoption-framework/scenarios/oracle-on-azure/oracle-security-overview-odaa
- https://learn.microsoft.com/en-us/azure/oracle/oracle-db/oracle-database-network-plan
- https://docs.oracle.com/en-us/iaas/Content/database-at-azure/overview.htm
