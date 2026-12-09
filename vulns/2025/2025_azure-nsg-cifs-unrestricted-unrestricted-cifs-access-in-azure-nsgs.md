---
title: 'azure-nsg-cifs-unrestricted: Unrestricted CIFS Access in Azure NSGs'
cve: ''
severity: 高危
type: ''
vendor: microsoft
product: Azure NSG
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/network/azure-nsg-cifs-unrestricted.yaml
biupoc_url: https://poc.biu.life/ti/KGhcaczXBfZh4EcQ8gqVnW8b4nxeWAuWIqqK-tEkdb8KBS1NoZNnwrjJDhSU6Gh4wmr_o-zP3f79zLNhAv7PeAAYEyZ9dKjnIK44TqYRGRI
references:
- https://www.binadox.com/blog/binadox-article-unrestricted-cifs-access/
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/Network/unrestricted-cifs-access.html
- https://learn.microsoft.com/en-us/azure/virtual-network/network-security-groups-overview
- https://learn.microsoft.com/en-us/azure/defender-for-cloud/recommendations-reference-networking
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/Network/
- https://www.corestack.io/azure-security-tools/nsg-azure/
---

# azure-nsg-cifs-unrestricted: Unrestricted CIFS Access in Azure NSGs

> 数据来源：[BiuPoC](https://poc.biu.life/ti/KGhcaczXBfZh4EcQ8gqVnW8b4nxeWAuWIqqK-tEkdb8KBS1NoZNnwrjJDhSU6Gh4wmr_o-zP3f79zLNhAv7PeAAYEyZ9dKjnIK44TqYRGRI) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Azure NSG
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that Microsoft Azure network security groups (NSGs) do not allow unrestricted access on TCP port 445, used by Common Internet File System (CIFS), to prevent unauthorized access.

## PoC

```yaml
id: azure-nsg-cifs-unrestricted
info:
  name: Unrestricted CIFS Access in Azure NSGs
  author: princechaddha
  severity: high
  description: |
    Ensure that Microsoft Azure network security groups (NSGs) do not allow unrestricted access on TCP port 445, used by Common Internet File System (CIFS), to prevent unauthorized access.
  impact: |
    Unrestricted access on TCP port 445 can expose network resources to risks such as unauthorized data access and data theft.
  remediation: |
    Modify NSG rules to restrict access on TCP port 445. Only allow known IPs, and consider implementing stronger security measures for sensitive file transfers.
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
      az network nsg rule list --nsg-name $nsg --resource-group $resourcegroup --query "[?direction=='Inbound' && access=='Allow' && protocol=='TCP' && (destinationPortRange=='445')]"

    matchers:
      - type: word
        words:
          - '"sourceAddressPrefix": "*"'
          - '"sourceAddressPrefix": "internet"'
          - '"sourceAddressPrefix": "any"'

    extractors:
      - type: dsl
        dsl:
          - 'nsg + " has unrestricted access on TCP port 445"'
# digest: 4a0a0047304502200ff7aed9f297814db0f36856e6bd6d32b2bed920955fd728ea4551af25b775d502210090983432a86c2dd81e3c8b97d6523e922eb9587df5ba286bbae2fa8b0688a515:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-nsg-cifs-unrestricted-unrestricted-cifs-access-in-azure-nsgs.yaml`](../../pocs/2025/2025_azure-nsg-cifs-unrestricted-unrestricted-cifs-access-in-azure-nsgs.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/network/azure-nsg-cifs-unrestricted.yaml
- https://www.binadox.com/blog/binadox-article-unrestricted-cifs-access/
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/Network/unrestricted-cifs-access.html
- https://learn.microsoft.com/en-us/azure/virtual-network/network-security-groups-overview
- https://learn.microsoft.com/en-us/azure/defender-for-cloud/recommendations-reference-networking
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/Network/
- https://www.corestack.io/azure-security-tools/nsg-azure/
