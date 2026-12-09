---
title: 'azure-nsg-rpc-unrestricted: Unrestricted RPC Access in Azure NSGs'
cve: ''
severity: 高危
type: ''
vendor: microsoft
product: Azure NSGs
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/network/azure-nsg-rpc-unrestricted.yaml
biupoc_url: https://poc.biu.life/ti/dm8_H_I5TkaCYTNi3tpZhIWp82BoK1JGZfYsgAEJ0uyZq1TYxM3Zzj8LouEakGElI57FVNgxgsYedMGvU2a-ZbeSECC7VP0xO8kshhE0
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/network/azure-nsg-rpc-unrestricted.yaml
- https://www.cloudanix.com/misconfig/azure/azurenetworkaudit
- https://learn.microsoft.com/en-us/azure/virtual-network/network-security-groups-overview
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/Network/unrestricted-ssh-access.html
---

# azure-nsg-rpc-unrestricted: Unrestricted RPC Access in Azure NSGs

> 数据来源：[BiuPoC](https://poc.biu.life/ti/dm8_H_I5TkaCYTNi3tpZhIWp82BoK1JGZfYsgAEJ0uyZq1TYxM3Zzj8LouEakGElI57FVNgxgsYedMGvU2a-ZbeSECC7VP0xO8kshhE0) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Azure NSGs
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that Microsoft Azure network security groups (NSGs) do not allow unrestricted access on TCP port 135, used by Remote Procedure Call (RPC), to prevent unauthorized access and potential exploitation of network services.

## PoC

```yaml
id: azure-nsg-rpc-unrestricted
info:
  name: Unrestricted RPC Access in Azure NSGs
  author: princechaddha
  severity: high
  description: |
    Ensure that Microsoft Azure network security groups (NSGs) do not allow unrestricted access on TCP port 135, used by Remote Procedure Call (RPC), to prevent unauthorized access and potential exploitation of network services.
  impact: |
    Unrestricted access on TCP port 135 can expose services to remote execution attacks or unauthorized procedures calls, leading to significant security vulnerabilities.
  remediation: |
    Configure NSG rules to restrict access on TCP port 135. Ensure only necessary systems can initiate RPC, and apply strict monitoring and logging to detect unusual activities.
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
      az network nsg rule list --nsg-name $nsg --resource-group $resourcegroup --query "[?direction=='Inbound' && access=='Allow' && protocol=='TCP' && (destinationPortRange=='135')]"

    matchers:
      - type: word
        words:
          - '"sourceAddressPrefix": "*"'
          - '"sourceAddressPrefix": "internet"'
          - '"sourceAddressPrefix": "any"'

    extractors:
      - type: dsl
        dsl:
          - 'nsg + " has unrestricted access on TCP port 135"'
# digest: 4a0a00473045022100d1f8acdd182598809ad7e962914639af5eaf97e33b8a6e065cf89ba96288918502200c9a4c0506bd03a27bc0939c468d695147cd9eed438100731f436ecef8ae03ff:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-nsg-rpc-unrestricted-unrestricted-rpc-access-in-azure-nsgs.yaml`](../../pocs/2025/2025_azure-nsg-rpc-unrestricted-unrestricted-rpc-access-in-azure-nsgs.yaml)


## 参考链接

- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/network/azure-nsg-rpc-unrestricted.yaml
- https://www.cloudanix.com/misconfig/azure/azurenetworkaudit
- https://learn.microsoft.com/en-us/azure/virtual-network/network-security-groups-overview
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/Network/unrestricted-ssh-access.html
