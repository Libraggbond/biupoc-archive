---
title: 'azure-nsg-ftp-unrestricted: Unrestricted FTP Access in Azure NSGs'
cve: ''
severity: 高危
type: ''
vendor: microsoft
product: Azure NSG
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/network/azure-nsg-ftp-unrestricted.yaml
biupoc_url: https://poc.biu.life/ti/Po6ogFT_H9A-3FgUDzW31oBejZKhx4JXGQb4B-49d1pBDxnnAal1N7CQNIZyFHjj2M6iar8zvso6FHzifyzivj5SbCqFtexRn7s1n_Ye
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/network/azure-nsg-ftp-unrestricted.yaml
- https://www.binadox.com/blog/binadox-article-unrestricted-ftp-access/
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/Network/unrestricted-ftp-access.html
- https://learn.microsoft.com/en-us/azure/virtual-network/network-security-groups-overview
- https://sola.security/questions-hub/how-to-identify-unrestricted-azure-network-access/
- https://learn.microsoft.com/en-us/azure/firewall/ftp-support
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
---

# azure-nsg-ftp-unrestricted: Unrestricted FTP Access in Azure NSGs

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Po6ogFT_H9A-3FgUDzW31oBejZKhx4JXGQb4B-49d1pBDxnnAal1N7CQNIZyFHjj2M6iar8zvso6FHzifyzivj5SbCqFtexRn7s1n_Ye) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Azure NSG
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that Microsoft Azure network security groups (NSGs) do not allow unrestricted access on TCP ports 20 and 21, used for File Transfer Protocol (FTP), to protect against unauthorized file transfers.

## PoC

```yaml
id: azure-nsg-ftp-unrestricted
info:
  name: Unrestricted FTP Access in Azure NSGs
  author: princechaddha
  severity: high
  description: |
    Ensure that Microsoft Azure network security groups (NSGs) do not allow unrestricted access on TCP ports 20 and 21, used for File Transfer Protocol (FTP), to protect against unauthorized file transfers.
  impact: |
    Unrestricted FTP access can lead to data breaches and unauthorized data manipulation or theft.
  remediation: |
    Update NSG rules to restrict FTP access by allowing only IP addresses that require FTP services on TCP ports 20 and 21.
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
      az network nsg rule list --nsg-name $nsg --resource-group $resourcegroup --query "[?direction=='Inbound' && access=='Allow' && protocol=='TCP' && (destinationPortRange=='20' || destinationPortRange=='21')]"

    matchers:
      - type: word
        words:
          - '"sourceAddressPrefix": "*"'
          - '"sourceAddressPrefix": "internet"'
          - '"sourceAddressPrefix": "any"'

    extractors:
      - type: dsl
        dsl:
          - 'nsg + " has unrestricted access on TCP ports 20 and 21"'
# digest: 490a0046304402200cdcd2a55425b7588b4e176f64ff98a64e10f2e99350a7427661a91c5cd2e55002204606387e501effff10d101b3ed9d03e686b6fb13c327cdbc0cd1fda336f40ec6:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-nsg-ftp-unrestricted-unrestricted-ftp-access-in-azure-nsgs.yaml`](../../pocs/2025/2025_azure-nsg-ftp-unrestricted-unrestricted-ftp-access-in-azure-nsgs.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/network/azure-nsg-ftp-unrestricted.yaml
- https://www.binadox.com/blog/binadox-article-unrestricted-ftp-access/
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/Network/unrestricted-ftp-access.html
- https://learn.microsoft.com/en-us/azure/virtual-network/network-security-groups-overview
- https://sola.security/questions-hub/how-to-identify-unrestricted-azure-network-access/
- https://learn.microsoft.com/en-us/azure/firewall/ftp-support
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
