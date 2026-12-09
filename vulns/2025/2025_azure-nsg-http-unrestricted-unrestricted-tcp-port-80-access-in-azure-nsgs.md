---
title: 'azure-nsg-http-unrestricted: Unrestricted TCP Port 80 Access in Azure NSGs'
cve: ''
severity: 高危
type: ''
vendor: microsoft
product: Azure NSG HTTP Unrestricted
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/network/azure-nsg-http-unrestricted.yaml
biupoc_url: https://poc.biu.life/ti/NogL9R5ix-zixvAN8UJuSOEzvGo2zX9bIcgF0bpJ8Pm7ggVH10FoPoXOIPRELXqJrdLwfpg4nVJ03z69rQpwfXERzBUPuLs804UuqNWAhSnOue0amr9H
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/network/azure-nsg-http-unrestricted.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/Network/unrestricted-http-access.html
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/azure-policies/azure-networking-policies/ensure-azure-http-port-80-access-from-the-internet-is-restricted
- https://hub.prowler.com/check/network_http_internet_access_restricted
- https://cloudanix.com/docs/azure/audit/azurenetworkaudit/rules/azure_audit_networksecurity_security_group_unrestricted_http_access_remediation
---

# azure-nsg-http-unrestricted: Unrestricted TCP Port 80 Access in Azure NSGs

> 数据来源：[BiuPoC](https://poc.biu.life/ti/NogL9R5ix-zixvAN8UJuSOEzvGo2zX9bIcgF0bpJ8Pm7ggVH10FoPoXOIPRELXqJrdLwfpg4nVJ03z69rQpwfXERzBUPuLs804UuqNWAhSnOue0amr9H) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Azure NSG HTTP Unrestricted
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that Microsoft Azure network security groups (NSGs) do not allow unrestricted access on TCP port 80 to protect against attackers using brute force methods to gain access to Azure virtual machines associated with these NSGs.

## PoC

```yaml
id: azure-nsg-http-unrestricted
info:
  name: Unrestricted TCP Port 80 Access in Azure NSGs
  author: princechaddha
  severity: high
  description: |
    Ensure that Microsoft Azure network security groups (NSGs) do not allow unrestricted access on TCP port 80 to protect against attackers using brute force methods to gain access to Azure virtual machines associated with these NSGs.
  impact: |
    Allowing unrestricted access on TCP port 80 can expose virtual machines to potential brute force attacks, increasing the risk of unauthorized access.
  remediation: |
    Modify NSG rules to restrict access on TCP port 80. Ensure that only known IPs are allowed, or implement additional authentication methods to protect against unauthorized access.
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
      az network nsg rule list --nsg-name $nsg --resource-group $resourcegroup --query "[?direction=='Inbound' && access=='Allow' && protocol=='TCP' && (destinationPortRange=='80')]"

    matchers:
      - type: word
        words:
          - '"sourceAddressPrefix": "*"'
          - '"sourceAddressPrefix": "internet"'
          - '"sourceAddressPrefix": "any"'

    extractors:
      - type: dsl
        dsl:
          - 'nsg + " has unrestricted access on TCP port 80"'
# digest: 4a0a00473045022100f53c22e343e487761805794f8693618416ed047189c159f690c73c2074818c080220286dd769b12a097661d32acba7157ae658e8893ede8d00ad4a477ebdb49a6b9f:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-nsg-http-unrestricted-unrestricted-tcp-port-80-access-in-azure-nsgs.yaml`](../../pocs/2025/2025_azure-nsg-http-unrestricted-unrestricted-tcp-port-80-access-in-azure-nsgs.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/network/azure-nsg-http-unrestricted.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/Network/unrestricted-http-access.html
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/azure-policies/azure-networking-policies/ensure-azure-http-port-80-access-from-the-internet-is-restricted
- https://hub.prowler.com/check/network_http_internet_access_restricted
- https://cloudanix.com/docs/azure/audit/azurenetworkaudit/rules/azure_audit_networksecurity_security_group_unrestricted_http_access_remediation
