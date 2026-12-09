---
title: 'azure-functionapp-vnet-integration-missing: Virtual Network Integration for Azure Functions Not Enabled'
cve: ''
severity: 高危
type: ''
vendor: microsoft
product: Azure Functionapp Vnet Integration
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/functions/azure-functionapp-vnet-integration-missing.yaml
biupoc_url: https://poc.biu.life/ti/pdArwNWGAZ-wK2aG3ymHIT6jYkP7h0IWlAo3AUGOHwn7PcM1bt5Nt4UPfXqK2P2omCqFuuT9llDHQlVtq97SkDhYIkkYNFUkJwiOJWlZGXj-ZfeujVTgJgf8R__EtpGWFGyflsXmoPDdIhDeBw
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/functions/azure-functionapp-vnet-integration-missing.yaml
- https://learn.microsoft.com/en-us/azure/app-service/configure-vnet-integration-enable
- https://learn.microsoft.com/en-us/azure/azure-functions/functions-networking-options
- https://learn.microsoft.com/en-us/azure/azure-functions/functions-create-vnet
- https://stackoverflow.com/questions/78588084/error-when-assigning-virtual-network-to-the-azure-function
- https://www.linkedin.com/pulse/resolving-azure-function-app-connectivity-issues-vnet-venkatesan-ae8mf
- https://learn.microsoft.com/en-us/azure/app-service/overview-vnet-integration
- https://github.com/projectdiscovery/nuclei-templates
- https://learn.microsoft.com/en-us/cli/azure/functionapp/vnet-integration?view=azure-cli-latest
---

# azure-functionapp-vnet-integration-missing: Virtual Network Integration for Azure Functions Not Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/pdArwNWGAZ-wK2aG3ymHIT6jYkP7h0IWlAo3AUGOHwn7PcM1bt5Nt4UPfXqK2P2omCqFuuT9llDHQlVtq97SkDhYIkkYNFUkJwiOJWlZGXj-ZfeujVTgJgf8R__EtpGWFGyflsXmoPDdIhDeBw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Azure Functionapp Vnet Integration
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

To follow Azure networking best practices and securely access cloud resources available within your Azure Virtual Network (VNet), ensure that Virtual Network integration is enabled for your Microsoft Azure Function Apps. With Virtual Network integration, you can restrict your Function App outbound connections to specific, trusted VNets only.

## PoC

```yaml
id: azure-functionapp-vnet-integration-missing
info:
  name: Virtual Network Integration for Azure Functions Not Enabled
  author: princechaddha
  severity: high
  description: |
    To follow Azure networking best practices and securely access cloud resources available within your Azure Virtual Network (VNet), ensure that Virtual Network integration is enabled for your Microsoft Azure Function Apps. With Virtual Network integration, you can restrict your Function App outbound connections to specific, trusted VNets only.
  impact: |
    Lack of Virtual Network integration may lead to insecure access to cloud resources, posing a security risk by allowing outbound connections to non-trusted networks.
  remediation: |
    Enable Virtual Network integration for your Azure Function Apps to secure connections to trusted Virtual Networks.
  reference:
    - https://docs.microsoft.com/en-us/azure/azure-functions/functions-networking-options
  tags: cloud,devops,azure,microsoft,functionapp,azure-cloud-config

flow: |
  code(1);
  for (let AppData of iterate(template.functionApps)) {
    AppData = JSON.parse(AppData);
    set("name", AppData.name);
    set("resourceGroup", AppData.resourceGroup);
    code(2);
  }

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: |
      az functionapp list --output json --query '[*].{name:name, resourceGroup:resourceGroup}'

    extractors:
      - type: json
        name: functionApps
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
      az functionapp show --name $name --resource-group $resourceGroup --query 'siteConfig.vnetName' --output json

    matchers:
      - type: word
        words:
          - ""

    extractors:
      - type: dsl
        dsl:
          - 'name + " does not have Virtual Network Integration enabled"'
# digest: 490a004630440220778c6fde3a9c8a69d90c50b005bdd2fedea830911a8b6720ec5f08d579338dea022056111fb3c94b630566bc013b68a12237b4295a35451d07dd20a8e557ad4736f3:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-functionapp-vnet-integration-missing-virtual-network-integration-for-azure-functions.yaml`](../../pocs/2025/2025_azure-functionapp-vnet-integration-missing-virtual-network-integration-for-azure-functions.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/functions/azure-functionapp-vnet-integration-missing.yaml
- https://learn.microsoft.com/en-us/azure/app-service/configure-vnet-integration-enable
- https://learn.microsoft.com/en-us/azure/azure-functions/functions-networking-options
- https://learn.microsoft.com/en-us/azure/azure-functions/functions-create-vnet
- https://stackoverflow.com/questions/78588084/error-when-assigning-virtual-network-to-the-azure-function
- https://www.linkedin.com/pulse/resolving-azure-function-app-connectivity-issues-vnet-venkatesan-ae8mf
- https://learn.microsoft.com/en-us/azure/app-service/overview-vnet-integration
- https://github.com/projectdiscovery/nuclei-templates
- https://learn.microsoft.com/en-us/cli/azure/functionapp/vnet-integration?view=azure-cli-latest
