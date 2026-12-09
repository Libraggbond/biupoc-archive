---
title: 'azure-nsg-icmp-unrestricted: Unrestricted ICMP Access in Azure NSGs'
cve: ''
severity: 高危
type: ''
vendor: microsoft
product: Azure NSG
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/network/azure-nsg-icmp-unrestricted.yaml
biupoc_url: https://poc.biu.life/ti/Qli0P3dydj6mHR6CCEuX7Gtd6BFhpEJUwdeaS9feKkLRgXgQ6M9hikuwfNQ0AEtcC56Wsbb0mil7edLNbLm9rhGZVGxn99RvA6NATo0aqVg
references:
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/Network/unrestricted-icmp-access.html
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://learn.microsoft.com/en-us/azure/virtual-network/network-security-groups-overview
- https://www.thomasmaurer.ch/2019/09/how-to-enable-ping-icmp-echo-on-an-azure-vm/
- https://techcommunity.microsoft.com/discussions/azure/how-to-enable-ping-icmp-echo-on-an-azure-vm/858351
- https://learn.microsoft.com/en-us/answers/questions/31780/create-icmp-nsg-rule-without-exposing-a-port
- https://github.com/hashicorp/terraform-provider-azurerm/issues/4068
- https://www.cloudbolt.io/azure-costs/azure-nsg/
---

# azure-nsg-icmp-unrestricted: Unrestricted ICMP Access in Azure NSGs

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Qli0P3dydj6mHR6CCEuX7Gtd6BFhpEJUwdeaS9feKkLRgXgQ6M9hikuwfNQ0AEtcC56Wsbb0mil7edLNbLm9rhGZVGxn99RvA6NATo0aqVg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Azure NSG
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that Microsoft Azure network security groups (NSGs) do not allow unrestricted inbound access using Internet Control Message Protocol (ICMP) to prevent potential network-related attacks.

## PoC

```yaml
id: azure-nsg-icmp-unrestricted
info:
  name: Unrestricted ICMP Access in Azure NSGs
  author: princechaddha
  severity: high
  description: |
    Ensure that Microsoft Azure network security groups (NSGs) do not allow unrestricted inbound access using Internet Control Message Protocol (ICMP) to prevent potential network-related attacks.
  impact: |
    Allowing unrestricted ICMP access can expose the network to various threats, including Denial of Service (DoS) attacks and network mapping.
  remediation: |
    Configure NSG rules to restrict ICMP traffic. Only allow necessary ICMP types and codes and monitor ICMP activity to detect unusual patterns.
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
      az network nsg rule list --nsg-name $nsg --resource-group $resourcegroup --query "[?direction=='Inbound' && access=='Allow' && protocol=='ICMP']"

    matchers:
      - type: word
        words:
          - '"sourceAddressPrefix": "*"'
          - '"sourceAddressPrefix": "internet"'
          - '"sourceAddressPrefix": "any"'

    extractors:
      - type: dsl
        dsl:
          - 'nsg + " has unrestricted access using ICMP"'
# digest: 4a0a0047304502210089b438f4ae1214e14e544ed586d1f4f1a0c9eb9dcd6287fec843530077218d0302202f9fa9ad71a860caa87ce4ed5dc05979444f79a1ce6076a1fb1cb85c2c4b8f7d:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-nsg-icmp-unrestricted-unrestricted-icmp-access-in-azure-nsgs.yaml`](../../pocs/2025/2025_azure-nsg-icmp-unrestricted-unrestricted-icmp-access-in-azure-nsgs.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/network/azure-nsg-icmp-unrestricted.yaml
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/Network/unrestricted-icmp-access.html
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://learn.microsoft.com/en-us/azure/virtual-network/network-security-groups-overview
- https://www.thomasmaurer.ch/2019/09/how-to-enable-ping-icmp-echo-on-an-azure-vm/
- https://techcommunity.microsoft.com/discussions/azure/how-to-enable-ping-icmp-echo-on-an-azure-vm/858351
- https://learn.microsoft.com/en-us/answers/questions/31780/create-icmp-nsg-rule-without-exposing-a-port
- https://github.com/hashicorp/terraform-provider-azurerm/issues/4068
- https://www.cloudbolt.io/azure-costs/azure-nsg/
