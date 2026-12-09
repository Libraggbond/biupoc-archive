---
title: 'azure-nsg-rdp-unrestricted: Unrestricted RDP Access in Azure NSGs'
cve: ''
severity: 高危
type: ''
vendor: microsoft
product: Azure NSG
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/network/azure-nsg-rdp-unrestricted.yaml
biupoc_url: https://poc.biu.life/ti/rM1T2St5ymrNqnB6ke-PDYSS2SOkQkuT-bCa4WZuF3HV2uyTBDExHUWyvLJpa7LrDeqMM08BXElq06Y8fxptfSR7DRkxjeNGwrP7Gp_R
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/network/azure-nsg-rdp-unrestricted.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://www.binadox.com/blog/binadox-article-unrestricted-rdp-access/
- https://learn.microsoft.com/en-us/troubleshoot/azure/virtual-machines/windows/troubleshoot-rdp-nsg-problem
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://thesleepyadmins.com/2018/11/24/azure-network-security-groups-nsg-to-restrict-management-access/
- https://praveenkumarsreeram.com/2020/09/10/azure-virtual-machines-restrict-remote-desktop-access-to-an-ip-address-using-network-security-groups/
---

# azure-nsg-rdp-unrestricted: Unrestricted RDP Access in Azure NSGs

> 数据来源：[BiuPoC](https://poc.biu.life/ti/rM1T2St5ymrNqnB6ke-PDYSS2SOkQkuT-bCa4WZuF3HV2uyTBDExHUWyvLJpa7LrDeqMM08BXElq06Y8fxptfSR7DRkxjeNGwrP7Gp_R) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Azure NSG
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that Microsoft Azure network security groups (NSGs) do not allow unrestricted access on TCP port 3389, used for Remote Desktop Protocol (RDP), to prevent unauthorized remote access.

## PoC

```yaml
id: azure-nsg-rdp-unrestricted
info:
  name: Unrestricted RDP Access in Azure NSGs
  author: princechaddha
  severity: high
  description: |
    Ensure that Microsoft Azure network security groups (NSGs) do not allow unrestricted access on TCP port 3389, used for Remote Desktop Protocol (RDP), to prevent unauthorized remote access.
  impact: |
    Unrestricted RDP access can lead to unauthorized access and control over virtual machines, potentially resulting in data theft or malicious activities.
  remediation: |
    Configure NSG rules to restrict RDP access to only trusted IP addresses. Consider using VPNs or other secure methods for remote access.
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
      az network nsg rule list --nsg-name $nsg --resource-group $resourcegroup --query "[?direction=='Inbound' && access=='Allow' && protocol=='TCP' && (destinationPortRange=='3389')]"

    matchers:
      - type: word
        words:
          - '"sourceAddressPrefix": "*"'
          - '"sourceAddressPrefix": "internet"'
          - '"sourceAddressPrefix": "any"'

    extractors:
      - type: dsl
        dsl:
          - 'nsg + " has unrestricted access on TCP port 3389"'
# digest: 490a00463044022005d9461f8e1b29e05becc55ffa4de18a2844fdc190505869da9208e8658e454c02201bb6f62d98e4d0d1b590759adecf0d23fc8a28a397627c05518a7d9934534c42:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-nsg-rdp-unrestricted-unrestricted-rdp-access-in-azure-nsgs.yaml`](../../pocs/2025/2025_azure-nsg-rdp-unrestricted-unrestricted-rdp-access-in-azure-nsgs.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/network/azure-nsg-rdp-unrestricted.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://www.binadox.com/blog/binadox-article-unrestricted-rdp-access/
- https://learn.microsoft.com/en-us/troubleshoot/azure/virtual-machines/windows/troubleshoot-rdp-nsg-problem
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://thesleepyadmins.com/2018/11/24/azure-network-security-groups-nsg-to-restrict-management-access/
- https://praveenkumarsreeram.com/2020/09/10/azure-virtual-machines-restrict-remote-desktop-access-to-an-ip-address-using-network-security-groups/
