---
title: 'azure-nsg-telnet-unrestricted: Unrestricted Telnet Access in Azure NSGs'
cve: ''
severity: 高危
type: ''
vendor: microsoft
product: Azure NSG
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/network/azure-nsg-telnet-unrestricted.yaml
biupoc_url: https://poc.biu.life/ti/tshg5MvdulE8b-zdLdUPUTBvES4U1bA59KiWdnXzB_IkuGOh0bPj7HFymGhQop5SReE38-XN_qzbG4qhQkasFzvnBZzt3_8MIcdYhXshL230
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/network/azure-nsg-telnet-unrestricted.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://www.binadox.com/blog/binadox-article-unrestricted-telnet-access/
- https://learn.microsoft.com/en-us/azure/virtual-network/network-security-groups-overview
- https://sola.security/questions-hub/how-to-identify-unrestricted-azure-network-access/
- https://learn.microsoft.com/en-us/azure/defender-for-cloud/recommendations-reference-networking
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/Network/unrestricted-ssh-access.html
---

# azure-nsg-telnet-unrestricted: Unrestricted Telnet Access in Azure NSGs

> 数据来源：[BiuPoC](https://poc.biu.life/ti/tshg5MvdulE8b-zdLdUPUTBvES4U1bA59KiWdnXzB_IkuGOh0bPj7HFymGhQop5SReE38-XN_qzbG4qhQkasFzvnBZzt3_8MIcdYhXshL230) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Azure NSG
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that Microsoft Azure network security groups (NSGs) do not allow unrestricted access on TCP port 23, used by Telnet, to prevent unauthorized command execution.

## PoC

```yaml
id: azure-nsg-telnet-unrestricted
info:
  name: Unrestricted Telnet Access in Azure NSGs
  author: princechaddha
  severity: high
  description: |
    Ensure that Microsoft Azure network security groups (NSGs) do not allow unrestricted access on TCP port 23, used by Telnet, to prevent unauthorized command execution.
  impact: |
    Unrestricted Telnet access can lead to unauthorized command execution, allowing attackers to gain control over network resources.
  remediation: |
    Modify NSG rules to restrict access on TCP port 23. Only allow access from secure, authenticated sources and consider using more secure alternatives like SSH.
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
      az network nsg rule list --nsg-name $nsg --resource-group $resourcegroup --query "[?direction=='Inbound' && access=='Allow' && protocol=='TCP' && (destinationPortRange=='23')]"

    matchers:
      - type: word
        words:
          - '"sourceAddressPrefix": "*"'
          - '"sourceAddressPrefix": "internet"'
          - '"sourceAddressPrefix": "any"'

    extractors:
      - type: dsl
        dsl:
          - 'nsg + " has unrestricted access on TCP port 23"'
# digest: 490a0046304402203ee06d83ef3e9a13b3e5f05f5b6f6e6f7ee88e4b354b23aba69995693d8ff89d02203a37f4cb28d4c529bab7466548b181750acb685e91704759ccb8925157e1e23f:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-nsg-telnet-unrestricted-unrestricted-telnet-access-in-azure-nsgs.yaml`](../../pocs/2025/2025_azure-nsg-telnet-unrestricted-unrestricted-telnet-access-in-azure-nsgs.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/network/azure-nsg-telnet-unrestricted.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://www.binadox.com/blog/binadox-article-unrestricted-telnet-access/
- https://learn.microsoft.com/en-us/azure/virtual-network/network-security-groups-overview
- https://sola.security/questions-hub/how-to-identify-unrestricted-azure-network-access/
- https://learn.microsoft.com/en-us/azure/defender-for-cloud/recommendations-reference-networking
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/Network/unrestricted-ssh-access.html
