---
title: 'azure-nsg-netbios-unrestricted: Unrestricted NetBIOS Access in Azure NSGs'
cve: ''
severity: 高危
type: ''
vendor: microsoft
product: Azure NSG NetBIOS
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/network/azure-nsg-netbios-unrestricted.yaml
biupoc_url: https://poc.biu.life/ti/X7j_hQg9S2kxdenyCvCsFnYm2uAJUEiwzfTjrMQWxOGrLrVsAGtbASqUqQLLcqCYMTT3RvUIn3H_yCwxcUH4CylAd0zjJdTvmBFhIZJC87dJTE7DcjE
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://www.binadox.com/blog/binadox-article-unrestricted-net-bios-access/
- https://learn.microsoft.com/en-us/azure/virtual-network/network-security-groups-overview
- https://gsl.dome9.com/D9.AZU.NET.44.html
---

# azure-nsg-netbios-unrestricted: Unrestricted NetBIOS Access in Azure NSGs

> 数据来源：[BiuPoC](https://poc.biu.life/ti/X7j_hQg9S2kxdenyCvCsFnYm2uAJUEiwzfTjrMQWxOGrLrVsAGtbASqUqQLLcqCYMTT3RvUIn3H_yCwxcUH4CylAd0zjJdTvmBFhIZJC87dJTE7DcjE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Azure NSG NetBIOS
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that Microsoft Azure network security groups (NSGs) do not allow unrestricted inbound access on TCP port 139 and UDP ports 137 and 138, used by NetBIOS, to protect against unauthorized network exploration and exploitation.

## PoC

```yaml
id: azure-nsg-netbios-unrestricted
info:
  name: Unrestricted NetBIOS Access in Azure NSGs
  author: princechaddha
  severity: high
  description: |
    Ensure that Microsoft Azure network security groups (NSGs) do not allow unrestricted inbound access on TCP port 139 and UDP ports 137 and 138, used by NetBIOS, to protect against unauthorized network exploration and exploitation.
  impact: |
    Unrestricted NetBIOS access can expose network systems to information enumeration, system exploitation, and potential unauthorized access.
  remediation: |
    Update NSG rules to limit NetBIOS access to only necessary and secure sources, thereby enhancing the overall security posture of your network infrastructure.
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
      az network nsg rule list --nsg-name $nsg --resource-group $resourcegroup --query "[?direction=='Inbound' && access=='Allow' && (protocol=='TCP' && destinationPortRange=='139' || protocol=='UDP' && (destinationPortRange=='137' || destinationPortRange=='138'))]"

    matchers:
      - type: word
        words:
          - '"sourceAddressPrefix": "*"'
          - '"sourceAddressPrefix": "internet"'
          - '"sourceAddressPrefix": "any"'

    extractors:
      - type: dsl
        dsl:
          - 'nsg + " has unrestricted access on NetBIOS ports"'
# digest: 490a004630440220458ae47d678828b0df4f37cfb2018e17c2f4b8e2212a8b90077cf12a20a8a512022003a23d9cdcc3115314053627db3ed94118c9b15e354e3ed42b9c3ef0f73db6ad:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-nsg-netbios-unrestricted-unrestricted-netbios-access-in-azure-nsgs.yaml`](../../pocs/2025/2025_azure-nsg-netbios-unrestricted-unrestricted-netbios-access-in-azure-nsgs.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/network/azure-nsg-netbios-unrestricted.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://www.binadox.com/blog/binadox-article-unrestricted-net-bios-access/
- https://learn.microsoft.com/en-us/azure/virtual-network/network-security-groups-overview
- https://gsl.dome9.com/D9.AZU.NET.44.html
