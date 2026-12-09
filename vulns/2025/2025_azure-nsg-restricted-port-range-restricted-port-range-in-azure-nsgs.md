---
title: 'azure-nsg-restricted-port-range: Restricted Port Range in Azure NSGs'
cve: ''
severity: 中危
type: ''
vendor: microsoft
product: Azure NSG
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/network/azure-nsg-unrestricted-port-range.yaml
biupoc_url: https://poc.biu.life/ti/1FPPmn_UunDBxjcqbh-CTZX19Z4wUVjPeocXfWTovt2WspFdQqpUAN34i6ZAzBl0coCLyt6O97zU2OUk0CGAUXxwJgD4vFk7VsiniDuBTA
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://learn.microsoft.com/en-us/azure/virtual-network/network-security-groups-overview
- https://www.binadox.com/blog/binadox-article-network-security-group-port-range/
- https://oneuptime.com/blog/post/2026-02-16-how-to-configure-network-security-group-rules-for-azure-virtual-machines/view
- https://www.azadvertizer.net/azpolicyadvertizer/network_deny-nsg-rule-inbound-from-internet-can-check-if-port-is-present-in-range_network-security-group.html
- https://learn.microsoft.com/en-us/answers/questions/1374791/policy-to-block-the-creation-of-nsgs-with-rules-th
---

# azure-nsg-restricted-port-range: Restricted Port Range in Azure NSGs

> 数据来源：[BiuPoC](https://poc.biu.life/ti/1FPPmn_UunDBxjcqbh-CTZX19Z4wUVjPeocXfWTovt2WspFdQqpUAN34i6ZAzBl0coCLyt6O97zU2OUk0CGAUXxwJgD4vFk7VsiniDuBTA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Azure NSG
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that Azure network security groups (NSGs) do not have ranges of ports configured to allow inbound traffic, which can expose associated virtual machines to Denial-of-Service (DoS) or brute-force attacks. Only specific ports required by your application should be open following cloud security best practices.

## PoC

```yaml
id: azure-nsg-restricted-port-range
info:
  name: Restricted Port Range in Azure NSGs
  author: princechaddha
  severity: medium
  description: |
    Ensure that Azure network security groups (NSGs) do not have ranges of ports configured to allow inbound traffic, which can expose associated virtual machines to Denial-of-Service (DoS) or brute-force attacks. Only specific ports required by your application should be open following cloud security best practices.
  impact: |
    Having a range of ports open can increase the vulnerability to DoS and brute-force attacks, compromising the security of your Azure virtual machine instances.
  remediation: |
    Modify the NSG rules to only allow inbound traffic on necessary ports specific to your application requirements. This practice minimizes potential attack vectors.
  reference:
    - https://docs.microsoft.com/en-us/azure/virtual-network/network-security-groups-overview
  tags: cloud,devops,azure,microsoft,nsg,azure-cloud-config

flow: |
  code(1);
  for (let NsgData of iterate(template.nsgdata)) {
    NsgData = JSON.parse(NsgData);
    set("nsg", NsgData.name);
    set("resourcegroup", NsgData.resourceGroup);
    code(2);
  }

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: |
      az network nsg list --output json --query '[*].{name:name, resourceGroup:resourceGroup}'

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
      az network nsg rule list --nsg-name $nsg --resource-group $resourcegroup --query "[?direction=='Inbound' && access=='Allow'].{PortRange:destinationPortRanges, Rule: name, Priority: priority}"

    matchers:
      - type: word
        words:
          - "0-65535"
          - "80-8080"
          - "111-32800"

    extractors:
      - type: json
        name: destinationPortRange
        internal: true
        json:
          - '.[].destinationPortRange'

      - type: dsl
        dsl:
          - 'nsg + " allows a range of ports " + destinationPortRange + " which may be vulnerable to attacks"'
# digest: 490a0046304402204617d5f1cdcd447933ed4fefb60af7211589234768be976c568df62a7317af99022005bf624a6ee84d2cd1b0a593af63782600012ccc5746e9f1f53fb963ecd81557:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-nsg-restricted-port-range-restricted-port-range-in-azure-nsgs.yaml`](../../pocs/2025/2025_azure-nsg-restricted-port-range-restricted-port-range-in-azure-nsgs.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/network/azure-nsg-unrestricted-port-range.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://learn.microsoft.com/en-us/azure/virtual-network/network-security-groups-overview
- https://www.binadox.com/blog/binadox-article-network-security-group-port-range/
- https://oneuptime.com/blog/post/2026-02-16-how-to-configure-network-security-group-rules-for-azure-virtual-machines/view
- https://www.azadvertizer.net/azpolicyadvertizer/network_deny-nsg-rule-inbound-from-internet-can-check-if-port-is-present-in-range_network-security-group.html
- https://learn.microsoft.com/en-us/answers/questions/1374791/policy-to-block-the-creation-of-nsgs-with-rules-th
