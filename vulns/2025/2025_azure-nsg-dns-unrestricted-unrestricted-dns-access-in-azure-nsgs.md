---
title: 'azure-nsg-dns-unrestricted: Unrestricted DNS Access in Azure NSGs'
cve: ''
severity: 高危
type: ''
vendor: microsoft
product: azure-nsg-dns-unrestricted
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/network/azure-nsg-dns-unrestricted.yaml
biupoc_url: https://poc.biu.life/ti/ebd-Jb7utydN6lkrJUSy7YG74IPZQ64Ifnge_-abRZbN64CUtCACFGYxgnMHwDFognWaeNRsTchvygX_UDKCRZb0BmuV07wS3jKGDxFs
references:
- https://www.binadox.com/blog/binadox-article-unrestricted-dns-access/
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/network/azure-nsg-dns-unrestricted.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://learn.microsoft.com/en-us/azure/virtual-network/network-security-groups-overview
- https://gsl.dome9.com/D9.AZU.NET.45.html
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
---

# azure-nsg-dns-unrestricted: Unrestricted DNS Access in Azure NSGs

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ebd-Jb7utydN6lkrJUSy7YG74IPZQ64Ifnge_-abRZbN64CUtCACFGYxgnMHwDFognWaeNRsTchvygX_UDKCRZb0BmuV07wS3jKGDxFs) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：azure-nsg-dns-unrestricted
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that Microsoft Azure network security groups (NSGs) do not allow unrestricted inbound access on TCP and UDP port 53 to prevent DNS amplification attacks and other DNS-related threats.

## PoC

```yaml
id: azure-nsg-dns-unrestricted
info:
  name: Unrestricted DNS Access in Azure NSGs
  author: princechaddha
  severity: high
  description: |
    Ensure that Microsoft Azure network security groups (NSGs) do not allow unrestricted inbound access on TCP and UDP port 53 to prevent DNS amplification attacks and other DNS-related threats.
  impact: |
    Allowing unrestricted access on TCP and UDP port 53 can make DNS servers vulnerable to various types of cyber attacks, disrupting network operations.
  remediation: |
    Restrict access to DNS services by configuring NSG rules to only allow trusted sources and necessary traffic on TCP and UDP port 53.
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
      az network nsg rule list --nsg-name $nsg --resource-group $resourcegroup --query "[?direction=='Inbound' && access=='Allow' && (protocol=='TCP' || protocol=='UDP') && (destinationPortRange=='53')]"

    matchers:
      - type: word
        words:
          - '"sourceAddressPrefix": "*"'
          - '"sourceAddressPrefix": "internet"'
          - '"sourceAddressPrefix": "any"'

    extractors:
      - type: dsl
        dsl:
          - 'nsg + " has unrestricted access on TCP and UDP port 53"'
# digest: 4a0a0047304502204889ed8818a8524f3159a1d3a3d76a735e91c7ad83e16baf1e7ff446d8170bff022100acc4945fdaf66e07b68ed825693f397becc30edabf5f5246d2f9ea13df264a75:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-nsg-dns-unrestricted-unrestricted-dns-access-in-azure-nsgs.yaml`](../../pocs/2025/2025_azure-nsg-dns-unrestricted-unrestricted-dns-access-in-azure-nsgs.yaml)


## 参考链接

- https://www.binadox.com/blog/binadox-article-unrestricted-dns-access/
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/network/azure-nsg-dns-unrestricted.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://learn.microsoft.com/en-us/azure/virtual-network/network-security-groups-overview
- https://gsl.dome9.com/D9.AZU.NET.45.html
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
