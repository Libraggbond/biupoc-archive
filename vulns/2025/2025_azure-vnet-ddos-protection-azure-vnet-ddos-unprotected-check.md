---
title: 'azure-vnet-ddos-protection: Azure VNet DDoS Unprotected Check'
cve: ''
severity: 中危
type: ''
vendor: microsoft
product: azure vnet ddos protection
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/network/azure-vnet-ddos-protection.yaml
biupoc_url: https://poc.biu.life/ti/NPMcogDSVr7oncldlzv5AQmqgU3vwlkiQj3hgJ80JqM768c4vLdAQMmT88wGDK5un5wcEIdePY0sOasw3aLQ9vBlb7P3MBjE0WnKdIs
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/network/azure-vnet-ddos-protection.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://techcommunity.microsoft.com/blog/azurenetworksecurityblog/assess-azure-ddos-protection-status-across-your-environment/4505969
- https://learn.microsoft.com/en-us/azure/ddos-protection/manage-ddos-protection
- https://learn.microsoft.com/en-us/azure/ddos-protection/ddos-protection-overview
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
---

# azure-vnet-ddos-protection: Azure VNet DDoS Unprotected Check

> 数据来源：[BiuPoC](https://poc.biu.life/ti/NPMcogDSVr7oncldlzv5AQmqgU3vwlkiQj3hgJ80JqM768c4vLdAQMmT88wGDK5un5wcEIdePY0sOasw3aLQ9vBlb7P3MBjE0WnKdIs) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：azure vnet ddos protection
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that DDoS Standard Protection feature is enabled for all your security-critical Microsoft Azure virtual networks (VNETs). DDoS Protection Standard is a premium paid cloud feature that offers enhanced Distributed Denial-of-Service (DDoS) mitigation capabilities via adaptive tuning, attack alert notifications, and telemetry to protect against the impacts of large DDoS attacks for all the protected resources available within your Azure virtual networks.

## PoC

```yaml
id: azure-vnet-ddos-protection
info:
  name: Azure VNet DDoS Unprotected Check
  author: princechaddha
  severity: medium
  description: |
    Ensure that DDoS Standard Protection feature is enabled for all your security-critical Microsoft Azure virtual networks (VNETs). DDoS Protection Standard is a premium paid cloud feature that offers enhanced Distributed Denial-of-Service (DDoS) mitigation capabilities via adaptive tuning, attack alert notifications, and telemetry to protect against the impacts of large DDoS attacks for all the protected resources available within your Azure virtual networks.
  impact: |
    Not enabling DDoS Standard Protection can leave your virtual networks vulnerable to distributed denial-of-service attacks, potentially leading to significant disruptions and loss of service.
  remediation: |
    Enable DDoS Standard Protection for all security-critical virtual networks in your Microsoft Azure subscription to mitigate the risks associated with DDoS attacks.
  reference:
    - https://docs.microsoft.com/en-us/azure/virtual-network/ddos-protection-overview
  tags: cloud,devops,azure,microsoft,ddos,azure-cloud-config

flow: |
  code(1);
  for (let VnetData of iterate(template.vnetdata)) {
    VnetData = JSON.parse(VnetData)
    set("vnet", VnetData.name)
    set("resourcegroup", VnetData.resourceGroup)
    code(2)
  }

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: |
      az network vnet list --query '[*].{name:name, resourceGroup:resourceGroup}' --output json

    extractors:
      - type: json
        name: vnetdata
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
      az network vnet show --resource-group $resourcegroup --name $vnet --query "provisioningState" --output json

    matchers:
      - type: word
        words:
          - 'false'

    extractors:
      - type: dsl
        dsl:
          - '"DDoS Protection is not enabled for " + vnet + " virtual network"'
# digest: 480a00453043021f41808862b3a7fa48d23b2db5bb3e9bbbbbde86d1511a61440119a9bd9a1e35022064f385768aad9ae411160ebc0cf968e00ef4b3165dbabc3859c0a04681e6a750:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-vnet-ddos-protection-azure-vnet-ddos-unprotected-check.yaml`](../../pocs/2025/2025_azure-vnet-ddos-protection-azure-vnet-ddos-unprotected-check.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/network/azure-vnet-ddos-protection.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://techcommunity.microsoft.com/blog/azurenetworksecurityblog/assess-azure-ddos-protection-status-across-your-environment/4505969
- https://learn.microsoft.com/en-us/azure/ddos-protection/manage-ddos-protection
- https://learn.microsoft.com/en-us/azure/ddos-protection/ddos-protection-overview
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
