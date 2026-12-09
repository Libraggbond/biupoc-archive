---
title: 'azure-blob-lifecycle-not-enabled: Azure Blob Storage Lifecycle Management Not Enabled'
cve: ''
severity: 中危
type: ''
vendor: microsoft
product: azure blob
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/storageaccounts/azure-blob-lifecycle-not-enabled.yaml
biupoc_url: https://poc.biu.life/ti/Huab6n1kc0Clpx-Mp91cTP3ZkWjb0MOob8lRI3zMzmLkVcoZsKSL3Qxkav6l_vxptpSCXtlKSwYwGpxhow_D8t6o0bnrvz8DYI671wnQh-G-ApUOhSkrRKubOGiZm1U
references:
- https://learn.microsoft.com/en-us/answers/questions/1282997/azure-blob-storage-life-cycle-management-not-worki
- https://learn.microsoft.com/en-us/azure/storage/blobs/lifecycle-management-policy-configure
- https://stackoverflow.com/questions/71449736/azure-lifecycle-policy-for-container-is-not-working
- https://github.com/Azure/azure-powershell/issues/11547
- https://learn.microsoft.com/en-us/azure/storage/blobs/lifecycle-management-overview
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/StorageAccounts/enable-life-cycle-management.html
- https://github.com/projectdiscovery/nuclei-templates/issues/10997
- https://www.sqlshack.com/data-lifecycle-management-in-azure-blob-storage/
- https://n2ws.com/blog/azure-storage-lifecycle-management-pro-tips
- https://oneuptime.com/blog/post/2026-02-16-how-to-set-up-azure-blob-storage-lifecycle-management-policies/view
---

# azure-blob-lifecycle-not-enabled: Azure Blob Storage Lifecycle Management Not Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Huab6n1kc0Clpx-Mp91cTP3ZkWjb0MOob8lRI3zMzmLkVcoZsKSL3Qxkav6l_vxptpSCXtlKSwYwGpxhow_D8t6o0bnrvz8DYI671wnQh-G-ApUOhSkrRKubOGiZm1U) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：azure blob
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure there is a lifecycle management policy configured for your Microsoft Azure Blob Storage data in order to meet compliance requirements when it comes to security and cost optimization. Azure Storage lifecycle management offers a rich, rule-based policy for general purpose and blob storage accounts. Use the lifecycle management policy to transition your Azure cloud data to the appropriate access tiers or expire it at the end of the data's lifecycle.

## PoC

```yaml
id: azure-blob-lifecycle-not-enabled
info:
  name: Azure Blob Storage Lifecycle Management Not Enabled
  author: princechaddha
  severity: medium
  description: |
    Ensure there is a lifecycle management policy configured for your Microsoft Azure Blob Storage data in order to meet compliance requirements when it comes to security and cost optimization. Azure Storage lifecycle management offers a rich, rule-based policy for general purpose and blob storage accounts. Use the lifecycle management policy to transition your Azure cloud data to the appropriate access tiers or expire it at the end of the data's lifecycle.
  impact: |
    Not having a lifecycle management policy in place can lead to non-compliance with security and cost management policies, potentially resulting in unnecessary costs and data exposure.
  remediation: |
    Configure a lifecycle management policy for your Azure Blob Storage accounts to enable automatic transitioning or expiration of data as appropriate.
  reference:
    - https://docs.microsoft.com/en-us/azure/storage/blobs/storage-lifecycle-management-concepts
  tags: cloud,devops,azure,microsoft,blob-storage,azure-cloud-config

flow: |
  code(1);
  for (let AccountData of iterate(template.accountList)) {
    AccountData = JSON.parse(AccountData);
    set("name", AccountData.name);
    set("resourceGroup", AccountData.resourceGroup);
    code(2);
  }

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: |
      az storage account list --query '[?kind!=`Storage`].{"Name":name,"ResourceGroup":resourceGroup}'

    extractors:
      - type: json
        name: accountList
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
      az storage account management-policy show --account-name "$name" --resource-group "$resourceGroup" --output json

    matchers-condition: and
    matchers:
      - type: word
        part: stderr
        words:
          - "No ManagementPolicy found for account"

    extractors:
      - type: dsl
        dsl:
          - 'name + " in " + resourceGroup + " has no lifecycle management policy enabled"'
# digest: 490a0046304402201c4bb86535502cbc6e4a99d662147bf332ae77c8ef152569112bc5fc2d8edce902206c755de6ae8912e41413af155cf9452abb5af6f92745869ae05807f3341ae295:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-blob-lifecycle-not-enabled-azure-blob-storage-lifecycle-management-not-enabled.yaml`](../../pocs/2025/2025_azure-blob-lifecycle-not-enabled-azure-blob-storage-lifecycle-management-not-enabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/storageaccounts/azure-blob-lifecycle-not-enabled.yaml
- https://learn.microsoft.com/en-us/answers/questions/1282997/azure-blob-storage-life-cycle-management-not-worki
- https://learn.microsoft.com/en-us/azure/storage/blobs/lifecycle-management-policy-configure
- https://stackoverflow.com/questions/71449736/azure-lifecycle-policy-for-container-is-not-working
- https://github.com/Azure/azure-powershell/issues/11547
- https://learn.microsoft.com/en-us/azure/storage/blobs/lifecycle-management-overview
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/StorageAccounts/enable-life-cycle-management.html
- https://github.com/projectdiscovery/nuclei-templates/issues/10997
- https://www.sqlshack.com/data-lifecycle-management-in-azure-blob-storage/
- https://n2ws.com/blog/azure-storage-lifecycle-management-pro-tips
- https://oneuptime.com/blog/post/2026-02-16-how-to-set-up-azure-blob-storage-lifecycle-management-policies/view
