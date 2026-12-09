---
title: 'azure-nsg-ssh-unrestricted: Unrestricted SSH Access in Azure NSGs'
cve: ''
severity: 高危
type: ''
vendor: microsoft
product: Azure NSG
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/network/azure-nsg-ssh-unrestricted.yaml
biupoc_url: https://poc.biu.life/ti/pY0ko-v5DbNO-Obc0HMjMWm78lrlyZvSdXSZ4Plss93nrrzi0VnQIFSRU_joCieEO4A0UPrY9dEo_5f9bizJ2lhjsFh4QW4yS3SpQT6f
references:
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/Network/unrestricted-ssh-access.html
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://help.drata.com/en/articles/9828856-test-268-azure-network-security-group-ssh-public-access-restricted
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/azure-policies/azure-networking-policies/bc-azr-networking-3
- https://learn.microsoft.com/en-us/answers/questions/1374791/policy-to-block-the-creation-of-nsgs-with-rules-th
- https://www.reddit.com/r/AZURE/comments/1fpxdil/nsg_not_blocking_ssh/
- https://learn.microsoft.com/en-us/troubleshoot/azure/virtual-network/virtual-network-troubleshoot-ssh-nsg-problem
- https://thesleepyadmins.com/2018/11/24/azure-network-security-groups-nsg-to-restrict-management-access/
- https://www.songer.pro/azure-networking-ensure-that-ssh-access-is-restricted-from-the-internet/
---

# azure-nsg-ssh-unrestricted: Unrestricted SSH Access in Azure NSGs

> 数据来源：[BiuPoC](https://poc.biu.life/ti/pY0ko-v5DbNO-Obc0HMjMWm78lrlyZvSdXSZ4Plss93nrrzi0VnQIFSRU_joCieEO4A0UPrY9dEo_5f9bizJ2lhjsFh4QW4yS3SpQT6f) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Azure NSG
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that Microsoft Azure network security groups (NSGs) do not allow unrestricted access on TCP port 22, used for Secure Shell (SSH), to prevent unauthorized access and potential breaches.

## PoC

```yaml
id: azure-nsg-ssh-unrestricted
info:
  name: Unrestricted SSH Access in Azure NSGs
  author: princechaddha
  severity: high
  description: |
    Ensure that Microsoft Azure network security groups (NSGs) do not allow unrestricted access on TCP port 22, used for Secure Shell (SSH), to prevent unauthorized access and potential breaches.
  impact: |
    Unrestricted SSH access can expose virtual machines and other resources to security risks such as brute force attacks, potentially compromising sensitive information.
  remediation: |
    Modify NSG rules to restrict SSH access by allowing only specific, trusted IP addresses to connect on TCP port 22.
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
      az network nsg rule list --nsg-name $nsg --resource-group $resourcegroup --query "[?direction=='Inbound' && access=='Allow' && protocol=='TCP' && (destinationPortRange=='22')]"

    matchers:
      - type: word
        words:
          - '"sourceAddressPrefix": "*"'
          - '"sourceAddressPrefix": "internet"'
          - '"sourceAddressPrefix": "any"'

    extractors:
      - type: dsl
        dsl:
          - 'nsg + " has unrestricted access on TCP port 22"'
# digest: 4b0a00483046022100a38b9826846e4b62a734e3f2daa7b2e6c63f2990119fdad01de703f54e75ff47022100ab091dcf5152092c10070be077a573e5853d9138f1fd9ea02bb35ad21c679cf6:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-nsg-ssh-unrestricted-unrestricted-ssh-access-in-azure-nsgs.yaml`](../../pocs/2025/2025_azure-nsg-ssh-unrestricted-unrestricted-ssh-access-in-azure-nsgs.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/network/azure-nsg-ssh-unrestricted.yaml
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/Network/unrestricted-ssh-access.html
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://help.drata.com/en/articles/9828856-test-268-azure-network-security-group-ssh-public-access-restricted
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/azure-policies/azure-networking-policies/bc-azr-networking-3
- https://learn.microsoft.com/en-us/answers/questions/1374791/policy-to-block-the-creation-of-nsgs-with-rules-th
- https://www.reddit.com/r/AZURE/comments/1fpxdil/nsg_not_blocking_ssh/
- https://learn.microsoft.com/en-us/troubleshoot/azure/virtual-network/virtual-network-troubleshoot-ssh-nsg-problem
- https://thesleepyadmins.com/2018/11/24/azure-network-security-groups-nsg-to-restrict-management-access/
- https://www.songer.pro/azure-networking-ensure-that-ssh-access-is-restricted-from-the-internet/
