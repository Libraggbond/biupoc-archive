---
title: 'azure-nsg-mongodb-unrestricted: Unrestricted MongoDB Access in Azure NSGs'
cve: ''
severity: 高危
type: ''
vendor: microsoft
product: Azure NSG MongoDB
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/network/azure-nsg-mongodb-unrestricted.yaml
biupoc_url: https://poc.biu.life/ti/bDyY7hNFTzz7HiJ33iZzBUNb2N_tTuL0sd1PqrUA5k1Ctiu1tgMrCY6GQ3pwmgo7m5CGXq7jpMlnIrF1npyTsj0ToPm9sluiVmOEWOvLu_nrZxjO
references:
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://www.binadox.com/blog/binadox-article-unrestricted-mongo-db-access/
- https://sola.security/questions-hub/how-to-identify-unrestricted-azure-network-access/
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/Network/
- https://medium.com/@sidharathbansal/why-reviewing-your-azure-nsg-rules-is-critical-how-to-automate-cleanup-d734a0d8c0f0
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/network/azure-nsg-mongodb-unrestricted.yaml
---

# azure-nsg-mongodb-unrestricted: Unrestricted MongoDB Access in Azure NSGs

> 数据来源：[BiuPoC](https://poc.biu.life/ti/bDyY7hNFTzz7HiJ33iZzBUNb2N_tTuL0sd1PqrUA5k1Ctiu1tgMrCY6GQ3pwmgo7m5CGXq7jpMlnIrF1npyTsj0ToPm9sluiVmOEWOvLu_nrZxjO) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Azure NSG MongoDB
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that Microsoft Azure network security groups (NSGs) do not allow unrestricted inbound access on TCP ports 27017, 27018, and 27019, used by MongoDB, to prevent unauthorized database access.

## PoC

```yaml
id: azure-nsg-mongodb-unrestricted
info:
  name: Unrestricted MongoDB Access in Azure NSGs
  author: princechaddha
  severity: high
  description: |
    Ensure that Microsoft Azure network security groups (NSGs) do not allow unrestricted inbound access on TCP ports 27017, 27018, and 27019, used by MongoDB, to prevent unauthorized database access.
  impact: |
    Allowing unrestricted access to MongoDB ports can expose databases to risks such as unauthorized data access, data manipulation, or data theft.
  remediation: |
    Modify NSG rules to restrict access on TCP ports 27017, 27018, and 27019. Only allow known IPs and implement database encryption and other security measures.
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
      az network nsg rule list --nsg-name $nsg --resource-group $resourcegroup --query "[?direction=='Inbound' && access=='Allow' && protocol=='TCP' && (destinationPortRange=='27017' || destinationPortRange=='27018' || destinationPortRange=='27019')]"

    matchers:
      - type: word
        words:
          - '"sourceAddressPrefix": "*"'
          - '"sourceAddressPrefix": "internet"'
          - '"sourceAddressPrefix": "any"'

    extractors:
      - type: dsl
        dsl:
          - 'nsg + " has unrestricted access on TCP ports 27017, 27018, and 27019"'
# digest: 4a0a00473045022100ba3a8a8309944df16b7e2c2db495c56fd09a955e4f32eed6cfe76dae19bc11030220280352a97b3464653ae90576880dc245dc4c5866d1d1efa5253db2d7577d2788:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-nsg-mongodb-unrestricted-unrestricted-mongodb-access-in-azure-nsgs.yaml`](../../pocs/2025/2025_azure-nsg-mongodb-unrestricted-unrestricted-mongodb-access-in-azure-nsgs.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://www.binadox.com/blog/binadox-article-unrestricted-mongo-db-access/
- https://sola.security/questions-hub/how-to-identify-unrestricted-azure-network-access/
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/Network/
- https://medium.com/@sidharathbansal/why-reviewing-your-azure-nsg-rules-is-critical-how-to-automate-cleanup-d734a0d8c0f0
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/network/azure-nsg-mongodb-unrestricted.yaml
