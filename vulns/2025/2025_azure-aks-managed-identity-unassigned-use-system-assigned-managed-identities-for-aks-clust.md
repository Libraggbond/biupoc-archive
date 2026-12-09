---
title: 'azure-aks-managed-identity-unassigned: Use System-Assigned Managed Identities for AKS Clusters'
cve: ''
severity: 中危
type: ''
vendor: microsoft
product: Azure AKS
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/aks/azure-aks-managed-identity-unassigned.yaml
biupoc_url: https://poc.biu.life/ti/V6zOmFdkDNH-sBlGcEUW4K2kCS2fwHbbeo9x8dHlDtD0izUJI2kih9UXL64BGGsIzTZOJMgdgaFxEj7Z66zD2Hg2TvZWnqre8Tx3vhmK_eACXS-9kjdIBjk0FZw8HMRptpY0Q-Q6GVA
references:
- https://learn.microsoft.com/en-us/azure/aks/system-assigned-managed-identity
- https://learn.microsoft.com/en-us/azure/aks/managed-identity-overview
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/aks/azure-aks-managed-identity-unassigned.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/AKS/user-assigned-managed-identity.html
- https://learn.microsoft.com/en-us/azure/aks/user-assigned-managed-identity
---

# azure-aks-managed-identity-unassigned: Use System-Assigned Managed Identities for AKS Clusters

> 数据来源：[BiuPoC](https://poc.biu.life/ti/V6zOmFdkDNH-sBlGcEUW4K2kCS2fwHbbeo9x8dHlDtD0izUJI2kih9UXL64BGGsIzTZOJMgdgaFxEj7Z66zD2Hg2TvZWnqre8Tx3vhmK_eACXS-9kjdIBjk0FZw8HMRptpY0Q-Q6GVA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Azure AKS
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that your Azure Kubernetes Service (AKS) clusters are using system-assigned managed identities to allow secure application access to other Azure cloud resources such as load balancers, managed disks, and key vaults.

## PoC

```yaml
id: azure-aks-managed-identity-unassigned
info:
  name: Use System-Assigned Managed Identities for AKS Clusters
  author: princechaddha
  severity: medium
  description: |
    Ensure that your Azure Kubernetes Service (AKS) clusters are using system-assigned managed identities to allow secure application access to other Azure cloud resources such as load balancers, managed disks, and key vaults.
  impact: |
    Not using system-assigned managed identities for AKS clusters can lead to inadequate security control, making it difficult to manage permissions and access securely.
  remediation: |
    Ensure that all AKS clusters are configured to use system-assigned managed identities. This can be set during the AKS cluster creation or can be updated on existing clusters.
  reference:
    - https://docs.microsoft.com/en-us/azure/aks/use-managed-identity
  tags: cloud,devops,azure,microsoft,aks,azure-cloud-config

flow: |
  code(1);
  for (let AKSData of iterate(template.clusterList)) {
    AKSData = JSON.parse(AKSData);
    set("name", AKSData.name);
    set("resourceGroup", AKSData.resourceGroup);
    code(2);
  }

self-contained: true
code:
  - engine:
      - sh
      - bash
    source: |
      az aks list --output json --query '[*].{name:name, resourceGroup:resourceGroup}'

    extractors:
      - type: json
        name: clusterList
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
      az aks show --name "$name" --resource-group "$resourceGroup" --query 'identity.type'

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "UserAssigned"

    extractors:
      - type: dsl
        dsl:
          - '"AKS cluster named " + name + " in resource group " + resourceGroup + " is not using a system-assigned managed identity"'
# digest: 4a0a0047304502202a8498770b1349430e703670b866eb89b414a4d20277cef7cd331d188ec7d02b022100f95d9b384172b889576ea39eb55a7c5b75b1959ee998826888d041b9a52808e6:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-aks-managed-identity-unassigned-use-system-assigned-managed-identities-for-aks-clust.yaml`](../../pocs/2025/2025_azure-aks-managed-identity-unassigned-use-system-assigned-managed-identities-for-aks-clust.yaml)


## 参考链接

- https://learn.microsoft.com/en-us/azure/aks/system-assigned-managed-identity
- https://learn.microsoft.com/en-us/azure/aks/managed-identity-overview
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/azure/aks/azure-aks-managed-identity-unassigned.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.0
- https://trendmicro.com/trendaivisiononecloudriskmanagement/knowledge-base/azure/AKS/user-assigned-managed-identity.html
- https://learn.microsoft.com/en-us/azure/aks/user-assigned-managed-identity
