---
title: 'azure-nsg-smtp-unrestricted: Unrestricted SMTP Access in Azure NSGs'
cve: ''
severity: 高危
type: ''
vendor: microsoft
product: Azure NSG
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/network/azure-nsg-smtp-unrestricted.yaml
biupoc_url: https://poc.biu.life/ti/0FJNvU9pSNMo9DtjRBjpywrSit2YWhPHh4FkzdXjhV96bjWW2M8AN4YO6yeXTPLEZfGWxOvPRy63cWcndkaoUh6-_2sllUDUesjvIY9DyvI
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/network/azure-nsg-smtp-unrestricted.yaml
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/Network/unrestricted-smtp-access.html
- https://orca.security/resources/blog/azure-virtual-machine-allows-direct-smtp-access-from-the-internet/
- https://learn.microsoft.com/en-us/troubleshoot/azure/virtual-network/troubleshoot-outbound-smtp-connectivity
- https://sola.security/questions-hub/how-to-identify-unrestricted-azure-network-access/
- https://gsl.dome9.com/D9.AZU.NET.48.html
- https://www.mailslurp.com/blog/azure-send-email/
---

# azure-nsg-smtp-unrestricted: Unrestricted SMTP Access in Azure NSGs

> 数据来源：[BiuPoC](https://poc.biu.life/ti/0FJNvU9pSNMo9DtjRBjpywrSit2YWhPHh4FkzdXjhV96bjWW2M8AN4YO6yeXTPLEZfGWxOvPRy63cWcndkaoUh6-_2sllUDUesjvIY9DyvI) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Azure NSG
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that Microsoft Azure network security groups (NSGs) do not allow unrestricted inbound access on TCP port 25, used for Simple Mail Transfer Protocol (SMTP), to prevent spam and unauthorized email relay.

## PoC

```yaml
id: azure-nsg-smtp-unrestricted
info:
  name: Unrestricted SMTP Access in Azure NSGs
  author: princechaddha
  severity: high
  description: |
    Ensure that Microsoft Azure network security groups (NSGs) do not allow unrestricted inbound access on TCP port 25, used for Simple Mail Transfer Protocol (SMTP), to prevent spam and unauthorized email relay.
  impact: |
    Allowing unrestricted access on TCP port 25 can lead to the misuse of email services, potentially resulting in blacklisting and denial of email service.
  remediation: |
    Configure NSG rules to restrict access to SMTP services on TCP port 25. Allow only trusted IP addresses to send emails and implement proper email authentication mechanisms.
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
      az network nsg rule list --nsg-name $nsg --resource-group $resourcegroup --query "[?direction=='Inbound' && access=='Allow' && protocol=='TCP' && (destinationPortRange=='25')]"

    matchers:
      - type: word
        words:
          - '"sourceAddressPrefix": "*"'
          - '"sourceAddressPrefix": "internet"'
          - '"sourceAddressPrefix": "any"'

    extractors:
      - type: dsl
        dsl:
          - 'nsg + " has unrestricted access on TCP port 25"'
# digest: 490a0046304402205f66e5d17279530d6dee792b670a3e2e9829be1efa2e29eca372c28c19f9625c02207b708fbb20821697c64ba0f7545be011d623adf21de9194794dc2b293119e846:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-nsg-smtp-unrestricted-unrestricted-smtp-access-in-azure-nsgs.yaml`](../../pocs/2025/2025_azure-nsg-smtp-unrestricted-unrestricted-smtp-access-in-azure-nsgs.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/network/azure-nsg-smtp-unrestricted.yaml
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/Network/unrestricted-smtp-access.html
- https://orca.security/resources/blog/azure-virtual-machine-allows-direct-smtp-access-from-the-internet/
- https://learn.microsoft.com/en-us/troubleshoot/azure/virtual-network/troubleshoot-outbound-smtp-connectivity
- https://sola.security/questions-hub/how-to-identify-unrestricted-azure-network-access/
- https://gsl.dome9.com/D9.AZU.NET.48.html
- https://www.mailslurp.com/blog/azure-send-email/
