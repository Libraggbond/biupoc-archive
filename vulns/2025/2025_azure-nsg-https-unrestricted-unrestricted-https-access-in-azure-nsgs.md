---
title: 'azure-nsg-https-unrestricted: Unrestricted HTTPS Access in Azure NSGs'
cve: ''
severity: 高危
type: ''
vendor: microsoft
product: Azure Network Security Groups
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/network/azure-nsg-https-unrestricted.yaml
biupoc_url: https://poc.biu.life/ti/0F3xWrFYe7zyty4-k5SYzdew-0RBoQWye3OXnu3NMSfi791nj9RJT56z4g3wzEFyaZfhTD_MKR1A8LtFuHoZWxXVIdPjLBU4hld6Z60OVnaQ9g
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/network/azure-nsg-https-unrestricted.yaml
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://github.com/projectdiscovery/nuclei-templates/issues/10997
- https://learn.microsoft.com/en-us/azure/virtual-network/network-security-groups-overview
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/Network/unrestricted-http-access.html
- https://intercept.cloud/en-gb/blogs/azure-network-security-groups
- https://www.binadox.com/blog/binadox-article-unrestricted-inbound-access-selected-ports/
---

# azure-nsg-https-unrestricted: Unrestricted HTTPS Access in Azure NSGs

> 数据来源：[BiuPoC](https://poc.biu.life/ti/0F3xWrFYe7zyty4-k5SYzdew-0RBoQWye3OXnu3NMSfi791nj9RJT56z4g3wzEFyaZfhTD_MKR1A8LtFuHoZWxXVIdPjLBU4hld6Z60OVnaQ9g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Azure Network Security Groups
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that Microsoft Azure network security groups (NSGs) do not allow unrestricted access on TCP port 443, used for HTTPS, to protect against unauthorized access and data breaches.

## PoC

```yaml
id: azure-nsg-https-unrestricted
info:
  name: Unrestricted HTTPS Access in Azure NSGs
  author: princechaddha
  severity: high
  description: |
    Ensure that Microsoft Azure network security groups (NSGs) do not allow unrestricted access on TCP port 443, used for HTTPS, to protect against unauthorized access and data breaches.
  impact: |
    Unrestricted access on TCP port 443 can expose sensitive data to interception and manipulation by malicious actors, potentially leading to significant security incidents.
  remediation: |
    Modify NSG rules to restrict access on TCP port 443. Only allow known IPs, and consider using advanced security measures such as Web Application Firewalls.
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
      az network nsg rule list --nsg-name $nsg --resource-group $resourcegroup --query "[?direction=='Inbound' && access=='Allow' && protocol=='TCP' && (destinationPortRange=='443')]"

    matchers:
      - type: word
        words:
          - '"sourceAddressPrefix": "*"'
          - '"sourceAddressPrefix": "internet"'
          - '"sourceAddressPrefix": "any"'

    extractors:
      - type: dsl
        dsl:
          - 'nsg + " has unrestricted access on TCP port 443"'
# digest: 4b0a004830460221009b956e348b75fc6406c9045c0203668fa9b5d8e06c32dc544b055390e1ac604b0221008c6a3ce3d36edccd02530af58fbf142d0d94bf3dbbb62f41df897d6f63d57946:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-nsg-https-unrestricted-unrestricted-https-access-in-azure-nsgs.yaml`](../../pocs/2025/2025_azure-nsg-https-unrestricted-unrestricted-https-access-in-azure-nsgs.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/network/azure-nsg-https-unrestricted.yaml
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://github.com/projectdiscovery/nuclei-templates/issues/10997
- https://learn.microsoft.com/en-us/azure/virtual-network/network-security-groups-overview
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/Network/unrestricted-http-access.html
- https://intercept.cloud/en-gb/blogs/azure-network-security-groups
- https://www.binadox.com/blog/binadox-article-unrestricted-inbound-access-selected-ports/
