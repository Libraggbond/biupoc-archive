---
title: 'azure-search-service-managed-identity-disabled: Azure Search Service Managed Identity Not Enabled'
cve: ''
severity: 中危
type: ''
vendor: microsoft
product: Azure Search Service Managed Identity Disabled
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/search/azure-search-service-managed-identity-disabled.yaml
biupoc_url: https://poc.biu.life/ti/WhJWQcRhzTUGi8SYXQofhw1Un9EQNW5bfAIrIfTfFB3Q-eopfk8eBGUQ3XuibCCK6JwiitbP_25GopsJj3gp7qax0vhaX5r_TYM6e4lseFYdcCJaVnzgB-pWeN1MKJ1ViLE
references: []
---

# azure-search-service-managed-identity-disabled: Azure Search Service Managed Identity Not Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/WhJWQcRhzTUGi8SYXQofhw1Un9EQNW5bfAIrIfTfFB3Q-eopfk8eBGUQ3XuibCCK6JwiitbP_25GopsJj3gp7qax0vhaX5r_TYM6e4lseFYdcCJaVnzgB-pWeN1MKJ1ViLE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Azure Search Service Managed Identity Disabled
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that your Microsoft Azure Search Service instances have system-assigned managed identities enabled in order to allow secure application access to other Azure resources such as storage accounts and key vaults.

## PoC

```yaml
id: azure-search-service-managed-identity-disabled
info:
  name: Azure Search Service Managed Identity Not Enabled
  author: princechaddha
  severity: medium
  description: |
    Ensure that your Microsoft Azure Search Service instances have system-assigned managed identities enabled in order to allow secure application access to other Azure resources such as storage accounts and key vaults.
  impact: |
    Not enabling system-assigned managed identities on Azure Search Service instances can lead to insecure access patterns and potential misconfigurations when accessing other Azure resources.
  remediation: |
    Enable system-assigned managed identities on your Azure Search Service instances to secure access to Azure resources.
  reference:
    - https://docs.microsoft.com/en-us/azure/search/search-managed-identities
  tags: cloud,devops,azure,microsoft,azure-search,azure-cloud-config

flow: |
  code(1);
  for (let ResourceGroupName of iterate(template.resourceGroupNames)) {
    set("resourceGroup", ResourceGroupName);
    code(2);
    for (let SearchServiceName of iterate(template.searchServiceNames)) {
      set("name", SearchServiceName);
      code(3);
    }
  }

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: |
      az group list --query "[].name"

    extractors:
      - type: json
        name: resourceGroupNames
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
      az search service list --resource-group "$resourceGroup" --query '[].{Name:name}'

    extractors:
      - type: json
        name: searchServiceNames
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
      az search service show --name "$name" --resource-group "$resourceGroup" --query '{"ManagedIdentity": identity}'

    matchers-condition: and
    matchers:
      - type: word
        words:
          - '"ManagedIdentity": null'

    extractors:
      - type: dsl
        dsl:
          - 'name + " in " + resourceGroup + " does not have managed identity enabled"'
# digest: 490a0046304402201360a84898fed0248b9f87d32f7e55a7370e17a2a768a39ecc8f00681cb0cdfa02201a3ae06fa109ac00c8dd71e3158ddf8d616870f5b315d1d98fc9ea05cd2cdf34:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-search-service-managed-identity-disabled-azure-search-service-managed-identity-not-e.yaml`](../../pocs/2025/2025_azure-search-service-managed-identity-disabled-azure-search-service-managed-identity-not-e.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/search/azure-search-service-managed-identity-disabled.yaml
- 无
