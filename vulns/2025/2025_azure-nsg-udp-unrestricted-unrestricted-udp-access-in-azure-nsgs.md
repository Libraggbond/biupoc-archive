---
title: 'azure-nsg-udp-unrestricted: Unrestricted UDP Access in Azure NSGs'
cve: ''
severity: 高危
type: ''
vendor: microsoft
product: Azure NSG
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/network/azure-nsg-udp-unrestricted.yaml
biupoc_url: https://poc.biu.life/ti/zgJj2HmM0umQQvp2inVP5f2bXn1GYjQ44_uSpg_IldBkxWjXF1TUDrnPBunx9pf26dajhJ7TWYy1AipGiROTvfcxxUQ28pfwfz_IXXo2
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/network/azure-nsg-udp-unrestricted.yaml
- https://www.binadox.com/blog/binadox-article-unrestricted-udp-access/
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/Network/unrestricted-udp-access.html
- https://docs.datadoghq.com/security/code_security/iac_security/iac_rules/terraform/azure/udp_services_not_restricted_from_internet/
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/azure-policies/azure-networking-policies/ensure-that-udp-services-are-restricted-from-the-internet
- https://learn.microsoft.com/en-us/azure/virtual-network/network-security-groups-overview
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/Network/unrestricted-inbound-access-selected-ports.html
---

# azure-nsg-udp-unrestricted: Unrestricted UDP Access in Azure NSGs

> 数据来源：[BiuPoC](https://poc.biu.life/ti/zgJj2HmM0umQQvp2inVP5f2bXn1GYjQ44_uSpg_IldBkxWjXF1TUDrnPBunx9pf26dajhJ7TWYy1AipGiROTvfcxxUQ28pfwfz_IXXo2) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Azure NSG
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that Microsoft Azure network security groups (NSGs) do not allow unrestricted inbound access on UDP ports to prevent unauthorized access and potential exploitation of vulnerabilities.

## PoC

```yaml
id: azure-nsg-udp-unrestricted
info:
  name: Unrestricted UDP Access in Azure NSGs
  author: princechaddha
  severity: high
  description: |
    Ensure that Microsoft Azure network security groups (NSGs) do not allow unrestricted inbound access on UDP ports to prevent unauthorized access and potential exploitation of vulnerabilities.
  impact: |
    Allowing unrestricted access on UDP ports can expose network resources to various types of cyber attacks, including DDoS attacks and data exfiltration.
  remediation: |
    Restrict access to UDP ports by configuring NSG rules to only allow trusted sources and necessary traffic. Implement additional security measures where possible.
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
      az network nsg rule list --nsg-name $nsg --resource-group $resourcegroup --query "[?direction=='Inbound' && access=='Allow' && protocol=='UDP']"

    matchers:
      - type: word
        words:
          - '"sourceAddressPrefix": "*"'
          - '"sourceAddressPrefix": "internet"'
          - '"sourceAddressPrefix": "any"'

    extractors:
      - type: dsl
        dsl:
          - 'nsg + " has unrestricted access on UDP ports"'
# digest: 490a004630440220479c5e2619d3075f930464189966765a8c6214f1d5627837077dfa3bf6fc478f022018bb56ac10f03fcfad227b5d30456c4218b84af0a45a7b2bc0f5406d29fb3ff9:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-nsg-udp-unrestricted-unrestricted-udp-access-in-azure-nsgs.yaml`](../../pocs/2025/2025_azure-nsg-udp-unrestricted-unrestricted-udp-access-in-azure-nsgs.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/network/azure-nsg-udp-unrestricted.yaml
- https://www.binadox.com/blog/binadox-article-unrestricted-udp-access/
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/Network/unrestricted-udp-access.html
- https://docs.datadoghq.com/security/code_security/iac_security/iac_rules/terraform/azure/udp_services_not_restricted_from_internet/
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/azure-policies/azure-networking-policies/ensure-that-udp-services-are-restricted-from-the-internet
- https://learn.microsoft.com/en-us/azure/virtual-network/network-security-groups-overview
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/Network/unrestricted-inbound-access-selected-ports.html
