---
title: 'azure-storage-private-endpoint-unconfigured: Azure Storage Private Endpoint Not Configured'
cve: ''
severity: 高危
type: ''
vendor: microsoft
product: Azure Storage Private Endpoint
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/storageaccounts/azure-storage-private-endpoint-unconfigured.yaml
biupoc_url: https://poc.biu.life/ti/yBCYyVqVBcFh4TTCbkBXYtZVVIS7jtUgTCM6xpoGA-zgnOlroW-Mo5MG-3QibJfbv5jiSNgj7-7BTKqSs_Pl-1R_Ol7-cYPuharWR4U1F7E23We-lNe3JiayZQ
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/storageaccounts/azure-storage-private-endpoint-unconfigured.yaml
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/azure-policies/azure-general-policies/bc-azure-2-33
- https://learn.microsoft.com/en-us/azure/storage/common/storage-private-endpoints
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://learn.microsoft.com/en-us/troubleshoot/azure/private-link/troubleshoot-private-endpoint-connectivity
- https://thomasthornton.cloud/setting-up-and-using-private-endpoints-in-azure-with-a-storage-account-example-in-terraform/
- https://tighetec.co.uk/2021/02/16/azure-storage-account-private-endpoint/
---

# azure-storage-private-endpoint-unconfigured: Azure Storage Private Endpoint Not Configured

> 数据来源：[BiuPoC](https://poc.biu.life/ti/yBCYyVqVBcFh4TTCbkBXYtZVVIS7jtUgTCM6xpoGA-zgnOlroW-Mo5MG-3QibJfbv5jiSNgj7-7BTKqSs_Pl-1R_Ol7-cYPuharWR4U1F7E23We-lNe3JiayZQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Azure Storage Private Endpoint
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that private endpoints are configured for Microsoft Azure Storage accounts in order to allow clients and services to securely access data located over a network via an encrypted Private Link connection.

## PoC

```yaml
id: azure-storage-private-endpoint-unconfigured
info:
  name: Azure Storage Private Endpoint Not Configured
  author: princechaddha
  severity: high
  description: |
    Ensure that private endpoints are configured for Microsoft Azure Storage accounts in order to allow clients and services to securely access data located over a network via an encrypted Private Link connection.
  impact: |
    Not using private endpoints for Azure Storage accounts can expose sensitive data to potential breaches by allowing data transmission over less secure networks.
  remediation: |
    Configure private endpoints for your Azure Storage accounts to ensure secure access via Private Link.
  reference:
    - https://docs.microsoft.com/en-us/azure/storage/common/storage-private-endpoints
  tags: cloud,devops,azure,microsoft,azure-storage,azure-cloud-config

flow: |
  code(1);
  for (let StorageAccount of iterate(template.storageAccounts)) {
    StorageAccount = JSON.parse(StorageAccount);
    set("name", StorageAccount.Name);
    code(2);
  }

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: |
      az storage account list --query '[*].{"Name":name}'

    extractors:
      - type: json
        name: storageAccounts
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
      az storage account show --name "$name" --query 'privateEndpointConnections' --output json

    matchers-condition: and
    matchers:
      - type: word
        words:
          - '[]'

    extractors:
      - type: dsl
        dsl:
          - 'name + " does not have any configured private endpoints."'
# digest: 490a00463044022019d3cb02a2ff0c90b9e27e712ef3d14df944021c648146c42b15255bded981c002205222331c4b2027f4b15f24400cb180ae29f8e388a9b71cd17dbd8254bfe455a2:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-storage-private-endpoint-unconfigured-azure-storage-private-endpoint-not-configured.yaml`](../../pocs/2025/2025_azure-storage-private-endpoint-unconfigured-azure-storage-private-endpoint-not-configured.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/storageaccounts/azure-storage-private-endpoint-unconfigured.yaml
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/azure-policies/azure-general-policies/bc-azure-2-33
- https://learn.microsoft.com/en-us/azure/storage/common/storage-private-endpoints
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://github.com/projectdiscovery/nuclei-templates/discussions/11743
- https://learn.microsoft.com/en-us/troubleshoot/azure/private-link/troubleshoot-private-endpoint-connectivity
- https://thomasthornton.cloud/setting-up-and-using-private-endpoints-in-azure-with-a-storage-account-example-in-terraform/
- https://tighetec.co.uk/2021/02/16/azure-storage-account-private-endpoint/
