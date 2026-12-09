---
title: 'azure-nsg-mysql-unrestricted: Unrestricted MySQL Database Access in Azure NSGs'
cve: ''
severity: 高危
type: ''
vendor: microsoft
product: Azure NSG MySQL Unrestricted
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/network/azure-nsg-mysql-unrestricted.yaml
biupoc_url: https://poc.biu.life/ti/wH792-iJHXZBUqbsZfF_pttr25Ca-T4XEjj-N5lAUnK0ZA_tWS_p8wzeQ8bs7JZRDWHMYcWZfLqiUAFTzuelx3UUGzimWQoHZ1ysEMe_1iJuc4l--ekaLS3gZg
references:
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/Network/unrestricted-mysql-access.html
- https://www.binadox.com/blog/binadox-article-unrestricted-mysql-access/
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://www.cloudanix.com/misconfig/azure/azurenetworkaudit
- https://learn.microsoft.com/en-us/azure/mysql/flexible-server/concepts-networking-public
- https://learn.microsoft.com/en-us/azure/mysql/flexible-server/security-overview
---

# azure-nsg-mysql-unrestricted: Unrestricted MySQL Database Access in Azure NSGs

> 数据来源：[BiuPoC](https://poc.biu.life/ti/wH792-iJHXZBUqbsZfF_pttr25Ca-T4XEjj-N5lAUnK0ZA_tWS_p8wzeQ8bs7JZRDWHMYcWZfLqiUAFTzuelx3UUGzimWQoHZ1ysEMe_1iJuc4l--ekaLS3gZg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Azure NSG MySQL Unrestricted
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that Microsoft Azure network security groups (NSGs) do not allow unrestricted ingress access on TCP port 3306, used by MySQL Database, to prevent unauthorized database access and potential data breaches.

## PoC

```yaml
id: azure-nsg-mysql-unrestricted
info:
  name: Unrestricted MySQL Database Access in Azure NSGs
  author: princechaddha
  severity: high
  description: |
    Ensure that Microsoft Azure network security groups (NSGs) do not allow unrestricted ingress access on TCP port 3306, used by MySQL Database, to prevent unauthorized database access and potential data breaches.
  impact: |
    Allowing unrestricted access on TCP port 3306 can expose MySQL databases to unauthorized access, potentially leading to data loss, data theft, or malicious data manipulation.
  remediation: |
    Modify NSG rules to restrict access on TCP port 3306. Allow connections only from trusted and necessary IP addresses to secure the MySQL databases against unauthorized access.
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
      az network nsg rule list --nsg-name $nsg --resource-group $resourcegroup --query "[?direction=='Inbound' && access=='Allow' && protocol=='TCP' && (destinationPortRange=='3306')]"

    matchers:
      - type: word
        words:
          - '"sourceAddressPrefix": "*"'
          - '"sourceAddressPrefix": "internet"'
          - '"sourceAddressPrefix": "any"'

    extractors:
      - type: dsl
        dsl:
          - 'nsg + " has unrestricted access on TCP port 3306"'
# digest: 4a0a00473045022100fb785cc5c71873be7e6adafdaff8d5af669c6fbcc4738792b55484cba46c1c460220484ce049336e8b81f53326151ed2d0b86429e93b9970f2373a389ad28da9038a:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-nsg-mysql-unrestricted-unrestricted-mysql-database-access-in-azure-nsgs.yaml`](../../pocs/2025/2025_azure-nsg-mysql-unrestricted-unrestricted-mysql-database-access-in-azure-nsgs.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/network/azure-nsg-mysql-unrestricted.yaml
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/Network/unrestricted-mysql-access.html
- https://www.binadox.com/blog/binadox-article-unrestricted-mysql-access/
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://www.cloudanix.com/misconfig/azure/azurenetworkaudit
- https://learn.microsoft.com/en-us/azure/mysql/flexible-server/concepts-networking-public
- https://learn.microsoft.com/en-us/azure/mysql/flexible-server/security-overview
